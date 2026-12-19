"""Analyzer choice, configuration, and results interactions.

Next is checked for the Python result: the selected analyzer is stored, and
missing choices are rejected. Home records whether the leave dialog appears
for each analysis session state.
"""

import multiprocessing
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from unittest.mock import MagicMock

import pytest
from nicegui import run, ui
from nicegui.testing import User

from cibmangotree.analyzer_interface.params import TimeBinningValue
from cibmangotree.analyzers.hashtags.hashtags_base.interface import (
    COL_AUTHOR_ID,
    COL_POST,
    COL_TIME,
    PARAM_TIME_WINDOW,
)
from cibmangotree.analyzers.hashtags.hashtags_base.interface import (
    interface as hashtags_interface,
)
from cibmangotree.analyzers.ngrams.ngrams_base.interface import (
    interface as ngrams_interface,
)
from cibmangotree.app import App
from cibmangotree.gui.context import GUIContext
from cibmangotree.gui.pages.analysis_workflow.run_step import RunAnalysisStep
from cibmangotree.gui.session import GuiSession
from cibmangotree.gui.tests.e2e.helpers import (
    click_button,
    click_icon,
    open_app,
    seed_project,
)
from cibmangotree.importing.csv import CSVImporter


async def test_configure_without_a_project_returns_home(
    user: User, ui_app: App
) -> None:
    open_app(ui_app)
    await user.open("/configure_analysis")

    await user.should_see("No project selected. Redirecting", retries=20)
    await user.should_see("Your Projects", retries=20)


async def test_fork_starts_a_new_test(user: User, ui_app: App) -> None:
    project = seed_project(ui_app, "Fork project")
    session = open_app(ui_app)
    session.current_project = project
    session.project_loaded_from_storage = True
    await user.open("/select_analyzer_fork")

    await user.should_see("What do you want to do next?")
    user.find("Start a New Test").click()

    await user.should_see("Hashtag Test", retries=20)
    await user.should_see("Copypasta Test")


async def test_fork_reviews_previous_tests(user: User, ui_app: App) -> None:
    project = seed_project(ui_app, "Previous project")
    session = open_app(ui_app)
    session.current_project = project
    session.project_loaded_from_storage = True
    await user.open("/select_analyzer_fork")

    user.find("Review a Previous Test").click()

    await user.should_see("No previous tests have been found.", retries=20)
    user.find("Proceed").click()
    await user.should_see("No analyses available")


async def test_manage_analyses_opens_from_the_previous_page(
    user: User, ui_app: App
) -> None:
    project = seed_project(ui_app, "Managed project")
    session = open_app(ui_app)
    session.current_project = project
    session.project_loaded_from_storage = True
    await user.open("/select_previous_analyzer")

    user.find("Manage Analyses").click()
    await user.should_see("No analyses found", retries=20)
    click_button(user, "Close")
    await user.should_see("Review a Previous Analysis")


async def test_analyzer_next_requires_a_selection(user: User, ui_app: App) -> None:
    project = seed_project(ui_app, "Needs analyzer")
    session = open_app(ui_app)
    session.current_project = project
    await user.open("/configure_analysis")

    user.find("Next").click()

    await user.should_see("Please select an analyzer")
    assert session.selected_analyzer is None


async def test_selecting_an_analyzer_stores_the_choice(user: User, ui_app: App) -> None:
    project = seed_project(ui_app, "Mapped project")
    session = open_app(ui_app)
    session.current_project = project
    await user.open("/configure_analysis")

    click_button(user, "Hashtag Test")
    await user.should_see("How many accounts used it", retries=20)
    click_button(user, "Next")

    assert session.selected_analyzer is not None
    assert session.selected_analyzer.id == "hashtags"


async def test_post_analysis_opens_the_placeholder_dashboard(
    user: User, ui_app: App
) -> None:
    project = seed_project(ui_app, "Results project")
    session = open_app(ui_app)
    session.current_project = project
    await user.open("/post_analysis")

    await user.should_see("What would you like to do next?")
    await user.should_see("Open Results Dashboard")
    user.find("Open Results Folder").click()
    await user.should_see("No analysis to open")

    user.find("Open Results Dashboard").click()
    await user.should_see("Dashboard coming soon", retries=20)


async def test_ngram_dashboard_search_is_available(user: User, ui_app: App) -> None:
    project = seed_project(ui_app, "Ngram project")
    session = open_app(ui_app)
    session.current_project = project
    session.selected_analyzer = ngrams_interface
    session.selected_analyzer_name = ngrams_interface.name
    await user.open("/dashboard")

    await user.should_see("Filter repeated phrases", retries=20)
    await user.should_see("by keyword")
    user.find(kind=ui.input).type("paste")
    await user.should_see("No analysis found in the current session.", retries=20)


async def test_leaving_configuration_with_no_analyzer_goes_home(
    user: User, ui_app: App
) -> None:
    """Home leaves configuration directly when no analyzer has been chosen."""
    project = seed_project(ui_app, "Unconfigured project")
    session = open_app(ui_app)
    session.current_project = project
    await user.open("/configure_analysis")

    click_icon(user, "home")

    await user.should_see("Your Projects", retries=20)


async def test_leaving_after_selecting_an_analyzer_asks_for_confirmation(
    user: User, ui_app: App
) -> None:
    """Choosing an analyzer asks before Home leaves.

    Stay keeps the configuration screen. Leave returns to the project list.
    """
    project = seed_project(ui_app, "Chosen analyzer project")
    session = open_app(ui_app)
    session.current_project = project
    await user.open("/configure_analysis")

    click_button(user, "Hashtag Test")
    await user.should_see("How many accounts used it", retries=20)
    click_button(user, "Next")
    click_icon(user, "home")

    await user.should_see(
        "Your analysis has not been saved yet. Leave anyway?", retries=20
    )
    click_button(user, "Stay")
    await user.should_see("Hashtag Test", retries=20)

    click_icon(user, "home")
    await user.should_see(
        "Your analysis has not been saved yet. Leave anyway?", retries=20
    )
    click_button(user, "Leave")
    await user.should_see("Your Projects", retries=20)


async def test_leaving_an_analysis_loaded_from_storage_goes_home(
    user: User, ui_app: App
) -> None:
    """An analysis opened from storage can be left without a confirmation dialog."""
    project = seed_project(ui_app, "Stored analysis project")
    session = open_app(ui_app)
    session.current_project = project
    session.selected_analyzer = hashtags_interface
    session.selected_analyzer_name = hashtags_interface.name
    session.analysis_loaded_from_storage = True
    await user.open("/configure_analysis")

    click_icon(user, "home")

    await user.should_see("Your Projects", retries=20)


async def test_leaving_a_fresh_configuration_asks_for_confirmation(
    user: User, ui_app: App
) -> None:
    """A newly chosen analyzer asks before Home leaves configuration."""
    project = seed_project(ui_app, "Fresh configuration project")
    session = open_app(ui_app)
    session.current_project = project
    session.selected_analyzer = hashtags_interface
    session.selected_analyzer_name = hashtags_interface.name
    session.analysis_loaded_from_storage = False
    await user.open("/configure_analysis")

    click_icon(user, "home")

    await user.should_see(
        "Your analysis has not been saved yet. Leave anyway?", retries=20
    )


@pytest.fixture
def spawn_pool(monkeypatch: pytest.MonkeyPatch) -> ProcessPoolExecutor:
    """Give run.cpu_bound a spawn-based pool, matching macOS and Windows.

    Linux forks by default, which can deadlock once the test server is running.
    """
    pool = ProcessPoolExecutor(mp_context=multiprocessing.get_context("spawn"))
    monkeypatch.setattr(run, "process_pool", pool)
    yield pool
    pool.shutdown(wait=True, cancel_futures=True)


async def test_failed_analysis_can_be_closed(
    user: User, ui_app: App, tmp_path: Path, spawn_pool: ProcessPoolExecutor
) -> None:
    """A real worker failure shows its error, and Close leaves the dialog (#472)."""
    csv_path = tmp_path / "no_hashtags.csv"
    csv_path.write_text(
        f"{COL_AUTHOR_ID},{COL_TIME},{COL_POST}\n"
        "user01,2025-06-01T08:00:00,A quiet walk\n"
        "user02,2025-06-01T09:00:00,Trying a new recipe\n"
    )
    project = ui_app.create_project(
        "No hashtags", CSVImporter().init_session(str(csv_path))
    )
    session = GuiSession(context=GUIContext(app=ui_app))
    session.current_project = project
    session.selected_analyzer = hashtags_interface
    session.column_mapping = {col: col for col in (COL_AUTHOR_ID, COL_TIME, COL_POST)}
    session.analysis_params = {
        PARAM_TIME_WINDOW: TimeBinningValue(unit="hour", amount=1)
    }
    step = RunAnalysisStep(session, MagicMock())

    @ui.page("/run-step-failure")
    def page() -> None:
        ui.button("Run Test", on_click=step._start_analysis)

    await user.open("/run-step-failure")
    click_button(user, "Run Test")

    await user.should_see("appear to have no hashtags", retries=300)
    await user.should_see("Analysis failed")
    click_button(user, "Close")

    assert not any(dialog.value for dialog in user.find(kind=ui.dialog).elements)
