"""Behavior tests for gui.dashboards.ngrams.NgramsDashboardPage."""

from types import SimpleNamespace
from unittest.mock import MagicMock

from cibmangotree.gui.dashboards.base_dashboard import BaseDashboardPage
from cibmangotree.gui.dashboards.ngrams import NgramsDashboardPage
from cibmangotree.gui.session import GuiSession


def test_ngrams_dashboard_extends_base_dashboard() -> None:
    assert issubclass(NgramsDashboardPage, BaseDashboardPage)


def test_clearing_the_keyword_resets_without_enter(gui_session: GuiSession) -> None:
    page = NgramsDashboardPage(gui_session)
    page._chart = MagicMock()
    page._filter_text = "paste"
    page._filter_applied = True

    page._handle_filter_change(SimpleNamespace(value=""))

    assert page._filter_text is None
    assert page._filter_applied is False
    page._chart.update.assert_called_once()


def test_typing_a_keyword_waits_for_enter(gui_session: GuiSession) -> None:
    page = NgramsDashboardPage(gui_session)
    page._chart = MagicMock()

    page._handle_filter_change(SimpleNamespace(value="paste"))

    assert page._filter_text == "paste"
    assert page._filter_applied is False
    page._chart.update.assert_not_called()
