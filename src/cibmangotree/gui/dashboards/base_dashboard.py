"""
Base class for all analyzer dashboard pages.

Provides a standard layout shell for dashboards:
- Header inherited from GuiPage (with back-to-results navigation)
- A full-width content area for charts and tables
- Footer inherited from GuiPage

All analyzer-specific dashboard pages should subclass BaseDashboardPage
and implement render_content().
"""

import abc

from nicegui import ui

from cibmangotree.gui.base import GuiPage
from cibmangotree.gui.routes import gui_routes
from cibmangotree.gui.session import GuiSession
from cibmangotree.gui.theme import (
    COL_LOADING,
    STYLE_BLOCK,
    STYLE_HEIGHT_500,
    STYLE_HIDDEN,
    STYLE_LOADING_BOARD,
    STYLE_LOADING_CHART,
    STYLE_LOADING_MESSAGE,
    STYLE_LOADING_RAIL,
    STYLE_LOADING_SHELL,
    STYLE_LOADING_TITLE,
    TEXT_MUTED_MT_4,
    TEXT_NEGATIVE,
    TEXT_NEGATIVE_MT_4,
    WIDTH_FULL,
)


class BaseDashboardPage(GuiPage, abc.ABC):
    """
    Abstract base class for all analyzer dashboard pages.

    Extends GuiPage with dashboard-specific defaults:
    - Back button navigates to the post-analysis page
    - Title is derived from the selected analyzer name
    - Footer is shown

    Subclasses must set _secondary_analyzer_id to enable
    get_output_parquet_path() for loading analysis results.

    Subclasses implement render_content() to provide the actual
    charts, tables, and interactive controls for each analyzer.

    Usage:
        ```python
        class NgramsDashboardPage(BaseDashboardPage):
            _secondary_analyzer_id = ngram_stats_interface.id

            def render_content(self) -> None:
                ui.label("N-grams dashboard content here")
        ```
    """

    _secondary_analyzer_id: str | None = None

    def __init__(self, session: GuiSession):
        analyzer_name = (
            session.selected_analyzer_name
            if session.selected_analyzer_name
            else "Results Dashboard"
        )
        super().__init__(
            session=session,
            route=gui_routes.dashboard,
            title=f"{analyzer_name}: Results Dashboard",
            show_back_button=True,
            back_route=gui_routes.post_analysis,
            show_footer=True,
        )

    def get_output_parquet_path(self, output_id: str) -> str | None:
        """Get path to a secondary output parquet file for the current analysis."""
        analysis = self.session.current_analysis
        if analysis is None or self._secondary_analyzer_id is None:
            return None
        storage = self.session.app.context.storage
        try:
            return storage.get_secondary_output_parquet_path(
                analysis,
                self._secondary_analyzer_id,
                output_id,
            )
        except Exception:
            return None

    def get_primary_output_parquet_path(self, output_id: str) -> str | None:
        """
        Get path to a *primary* output parquet file for the current analysis.

        Dashboards need this to look up columns that a secondary output deliberately
        omits to keep its own file small (see `OutputDeNormalization`).
        """
        analysis = self.session.current_analysis
        if analysis is None:
            return None
        storage = self.session.app.context.storage
        try:
            return storage.get_primary_output_parquet_path(analysis, output_id)
        except Exception:
            return None

    def _create_loading_container(
        self,
        height_style: str = STYLE_HEIGHT_500,
        *,
        title: str | None = None,
    ) -> tuple[ui.column, ui.column]:
        """
        Create a loading spinner container and a (hidden) content container.

        Subclasses call this inside render_content() and later call
        _show_content() / _show_error() to switch states.

        Returns:
            (loading_container, content_container)
        """
        shell_style = STYLE_LOADING_BOARD if title else height_style
        loading_container = ui.column().classes(COL_LOADING).style(shell_style)
        with loading_container:
            if title:
                ui.label(title).style(STYLE_LOADING_TITLE)
                with ui.row().style(STYLE_LOADING_SHELL):
                    with ui.column().style(STYLE_LOADING_CHART):
                        ui.spinner("pie", size="xl")
                        ui.label("Loading dashboard...").style(STYLE_LOADING_MESSAGE)
                    ui.element("div").style(STYLE_LOADING_RAIL)
            else:
                ui.spinner("pie", size="xl")
                ui.label("Loading dashboard...").style(STYLE_LOADING_MESSAGE)

        content_container = (
            ui.column().classes(WIDTH_FULL).style(height_style).style(STYLE_HIDDEN)
        )

        return loading_container, content_container

    def _show_content(self, loading_container: ui.column, content_container: ui.column):
        """Switch from loading state to content display."""
        loading_container.style(STYLE_HIDDEN)
        content_container.style(STYLE_BLOCK)

    def _show_message_area(
        self,
        loading_container: ui.column,
        content_container: ui.column | None,
    ) -> None:
        """Make the loading container visible again after _show_content()."""
        loading_container.style(remove=STYLE_HIDDEN)
        if content_container is not None:
            content_container.style(STYLE_HIDDEN)

    def _show_error(
        self,
        loading_container: ui.column,
        message: str,
        content_container: ui.column | None = None,
    ) -> None:
        """Replace loading spinner with an error message in-place."""
        self._show_message_area(loading_container, content_container)
        loading_container.clear()
        with loading_container:
            ui.icon("error_outline", size="3rem").classes(TEXT_NEGATIVE)
            ui.label(message).classes(TEXT_NEGATIVE_MT_4)

    def _show_placeholder(
        self,
        loading_container: ui.column,
        message: str,
        content_container: ui.column | None = None,
    ) -> None:
        """Replace loading spinner with a neutral instruction message in-place."""
        self._show_message_area(loading_container, content_container)
        loading_container.clear()
        with loading_container:
            ui.label(message).classes(TEXT_MUTED_MT_4)

    @abc.abstractmethod
    def render_content(self) -> None:
        """Render dashboard-specific charts, tables, and controls."""
        raise NotImplementedError
