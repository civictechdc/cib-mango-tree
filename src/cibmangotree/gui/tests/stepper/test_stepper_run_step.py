"""Behavior tests for gui.pages.analysis_workflow.run_step.RunAnalysisStep."""

import asyncio
from queue import Queue
from threading import Event
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from nicegui import run, ui
from nicegui.testing import User

from cibmangotree.app.analysis_context import AnalysisQueueMessage
from cibmangotree.gui.pages.analysis_workflow import run_step
from cibmangotree.gui.pages.analysis_workflow.run_step import RunAnalysisStep
from cibmangotree.gui.session import GuiSession
from cibmangotree.gui.tests.e2e.helpers import click_button


async def test_run_step_prompts_when_no_analyzer(
    user: User, gui_session: GuiSession
) -> None:
    page = MagicMock()
    step = RunAnalysisStep(gui_session, page)

    @ui.page("/run-step")
    def page_render() -> None:
        step.render()

    await user.open("/run-step")
    await user.should_see("Please select an analyzer first")


def _send(queue: Queue, **message) -> None:
    queue.put(AnalysisQueueMessage(**message).model_dump())


class RunHarness:
    """Runs the step against a fake worker, without starting a process."""

    def __init__(self, session: GuiSession, monkeypatch: pytest.MonkeyPatch):
        self.session = session
        self.analyses: list[MagicMock] = []
        self.finished_runs = 0
        self.worker = None

        session.selected_analyzer = MagicMock(id="fake")
        session.selected_analyzer.name = "Fake Test"
        session.column_mapping = {"post": "text"}
        session.analysis_params = {"window": 1}
        session.current_project.column_dict = {"text": MagicMock()}
        session.current_project.create_analysis.side_effect = self._create_analysis
        session.app.context.suite.find_toposorted_secondary_analyzers.return_value = []

        async def cpu_bound(_callback, model, *args):
            queue = args[-2]
            return self.worker(model, queue)

        monkeypatch.setattr(
            run_step, "Manager", lambda: SimpleNamespace(Queue=Queue, Event=Event)
        )
        monkeypatch.setattr(run_step.run, "cpu_bound", cpu_bound)

        self.page = MagicMock()
        step = RunAnalysisStep(session, self.page)

        async def start() -> None:
            await step._start_analysis()
            self.finished_runs += 1

        @ui.page("/run-step")
        def page_render() -> None:
            step.render()
            ui.button("Run Test", on_click=start)

    def _create_analysis(self, *_args) -> MagicMock:
        analysis = MagicMock(is_draft=True, column_mapping={"post": "text"})
        self.analyses.append(analysis)
        return analysis

    async def wait_for_runs(self, count: int) -> None:
        async with asyncio.timeout(5):
            while self.finished_runs < count:
                await asyncio.sleep(0.02)


@pytest.fixture
def harness(
    gui_session_with_project: GuiSession, monkeypatch: pytest.MonkeyPatch
) -> RunHarness:
    return RunHarness(gui_session_with_project, monkeypatch)


def _dialog_is_open(user: User) -> bool:
    return any(dialog.value for dialog in user.find(kind=ui.dialog).elements)


def _worker_reports_error(_model, queue: Queue):
    _send(queue, type="analyzer_start", analyzer_name="Fake Test")
    _send(queue, type="step_start", step_name="Counting")
    _send(queue, type="error", message="bad column")
    raise run.SubprocessException("ValueError", "bad column", "Traceback: secret.py")


async def test_reported_error_is_shown_once_and_can_be_closed(
    user: User, harness: RunHarness
) -> None:
    harness.worker = _worker_reports_error
    await user.open("/run-step")
    click_button(user, "Run Test")
    await harness.wait_for_runs(1)

    await user.should_see("Analysis failed")
    errors = [
        label.text
        for label in user.find(kind=ui.label).elements
        if label.text.startswith("Error:")
    ]
    assert errors == ["Error: bad column"]
    await user.should_not_see(kind=ui.spinner)
    await user.should_not_see("Continue")
    harness.analyses[0].delete.assert_called_once()

    click_button(user, "Close")
    assert not _dialog_is_open(user)
    harness.page.navigate_to.assert_not_called()


@pytest.mark.parametrize(
    ("error", "expected"),
    [
        (RuntimeError("worker died"), "Error: worker died"),
        (RuntimeError(), "Error: RuntimeError"),
        (
            run.SubprocessException("OSError", "disk full", "Traceback: secret.py"),
            "Error: disk full",
        ),
    ],
)
async def test_worker_that_dies_without_reporting_can_be_closed(
    user: User, harness: RunHarness, error: Exception, expected: str
) -> None:
    def worker(_model, _queue):
        raise error

    harness.worker = worker
    await user.open("/run-step")
    click_button(user, "Run Test")
    await harness.wait_for_runs(1)

    await user.should_see(expected)
    await user.should_not_see("secret.py")
    click_button(user, "Close")
    assert not _dialog_is_open(user)


async def test_successful_run_offers_continue_and_not_close(
    user: User, harness: RunHarness
) -> None:
    def worker(model, queue: Queue):
        _send(queue, type="complete")
        return model

    harness.worker = worker
    await user.open("/run-step")
    click_button(user, "Run Test")
    await harness.wait_for_runs(1)

    await user.should_see("Continue")
    await user.should_not_see("Close")


async def test_analysis_can_be_retried_after_closing_a_failure(
    user: User, harness: RunHarness
) -> None:
    harness.worker = _worker_reports_error
    await user.open("/run-step")
    click_button(user, "Run Test")
    await harness.wait_for_runs(1)
    click_button(user, "Close")

    assert harness.session.column_mapping == {"post": "text"}
    assert harness.session.analysis_params == {"window": 1}

    click_button(user, "Run Test")
    await harness.wait_for_runs(2)
    assert len(harness.analyses) == 2
    assert _dialog_is_open(user)
