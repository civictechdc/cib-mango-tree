from typing import Any

from nicegui import ui

from cibmangotree.gui.base import GuiPage
from cibmangotree.gui.pages.analysis_workflow import (
    AnalyzerSelectionStep,
    ColumnMappingStep,
    ParamsConfigStep,
    RunAnalysisStep,
)
from cibmangotree.gui.routes import gui_routes
from cibmangotree.gui.session import GuiSession
from cibmangotree.gui.theme import (
    BLOCK_PT_6,
    BLOCK_PT_12,
    COL_CONTENT_START,
    STYLE_ACCENT_BUTTON,
    STYLE_CONTENT_WIDE_PAD_2,
    STYLE_STEP_NAV,
    STYLE_TEXT_BUTTON,
    WIDTH_FULL,
    gui_props,
)

STEP_NAMES = {
    "Select Test": "analyzer",
    "Map Columns": "columns",
    "Set Up Test": "params",
    "Run Analysis": "run",
}


class AnalysisConfigAndRunPage(GuiPage):
    """Combined analysis configuration using a stepper."""

    stepper: Any = None
    steps: dict = {}

    def __init__(self, session: GuiSession):
        config_title = "Configure Analysis"
        super().__init__(
            session=session,
            route=gui_routes.configure_analysis,
            title=(
                f"{session.current_project.display_name}: {config_title}"
                if session.current_project is not None
                else config_title
            ),
            show_back_button=True,
            back_route=gui_routes.select_analyzer_fork,
            show_footer=True,
        )

    def requires_exit_confirmation(self) -> bool:
        if self.session.analysis_loaded_from_storage:
            return False
        return self.session.selected_analyzer is not None

    def get_exit_confirmation_message(self) -> str:
        return "Your analysis has not been saved yet. Leave anyway?"

    def on_exit(self) -> None:
        self.session.reset_analysis_workflow()

    def render_content(self) -> None:
        """Render the stepper with all configuration steps."""
        if not self.require_project():
            return

        if self.session.project_just_created and self.session.current_project:
            self.session.project_just_created = False
            self.notify_success(
                f"Project '{self.session.current_project.display_name}' created successfully!"
            )

        with self.centered_content(
            style=STYLE_CONTENT_WIDE_PAD_2, classes=COL_CONTENT_START
        ):
            with (
                ui.stepper()
                .props(gui_props.stepper)
                .classes(WIDTH_FULL)
                .on_value_change(self._on_step_change) as stepper
            ):
                self.stepper = stepper

                self._render_analyzer_step()
                self._render_column_mapping_step()
                self._render_params_step()
                self._render_run_step()

    def _on_step_change(self, event) -> None:
        """Refresh the step content when navigating to it."""
        step_name = (
            event.value.name if hasattr(event.value, "name") else str(event.value)
        )
        step_key = STEP_NAMES.get(step_name)
        if step_key and step_key in self.steps:
            self.steps[step_key].render.refresh()

    def _render_analyzer_step(self) -> None:
        """Render Step 1: Analyzer Selection."""
        with ui.step("Select Test"):
            with ui.element().classes(BLOCK_PT_12):
                self.steps["analyzer"] = AnalyzerSelectionStep(self.session)
                self.steps["analyzer"].render()

            with ui.stepper_navigation().style(STYLE_STEP_NAV):
                ui.button("Back", on_click=self._handle_back_click, color=None).style(
                    STYLE_TEXT_BUTTON
                )
                ui.button(
                    "Next",
                    color="accent",
                    on_click=self._on_next_analyzer,
                ).style(STYLE_ACCENT_BUTTON)

    def _render_column_mapping_step(self) -> None:
        """Render Step 2: Column Mapping."""
        with ui.step("Map Columns"):
            with ui.element().classes(BLOCK_PT_6):
                self.steps["columns"] = ColumnMappingStep(self.session)
                self.steps["columns"].render()

            with ui.stepper_navigation().style(STYLE_STEP_NAV):
                ui.button("Back", on_click=self.stepper.previous, color=None).style(
                    STYLE_TEXT_BUTTON
                )
                ui.button(
                    "Next",
                    color="accent",
                    on_click=self._on_next_columns,
                ).style(STYLE_ACCENT_BUTTON)

    def _render_params_step(self) -> None:
        """Render Step 3: Parameter Configuration."""
        with ui.step("Set Up Test"):
            with ui.element().classes(BLOCK_PT_6):
                self.steps["params"] = ParamsConfigStep(self.session)
                self.steps["params"].render()

            with ui.stepper_navigation().style(STYLE_STEP_NAV):
                ui.button("Back", on_click=self.stepper.previous, color=None).style(
                    STYLE_TEXT_BUTTON
                )
                ui.button(
                    "Next",
                    color="accent",
                    on_click=self._on_next_params,
                ).style(STYLE_ACCENT_BUTTON)

    def _render_run_step(self) -> None:
        """Render Step 4: Run Analysis."""
        with ui.step("Run Analysis"):
            with ui.element().classes(BLOCK_PT_6):
                self.steps["run"] = RunAnalysisStep(
                    session=self.session,
                    page=self,
                )
                self.steps["run"].render()

            with ui.stepper_navigation().style(STYLE_STEP_NAV):
                ui.button("Back", on_click=self.stepper.previous, color=None).style(
                    STYLE_TEXT_BUTTON
                )
                ui.button(
                    "Run Test",
                    color="accent",
                    on_click=self._on_next_run,
                ).style(STYLE_ACCENT_BUTTON)

    async def _on_next_run(self) -> None:
        """Start the analysis from the summary step."""
        step = self.steps.get("run")
        if step:
            await step._start_analysis()

    def _on_next_analyzer(self) -> None:
        """Handle Next from analyzer selection step."""
        step = self.steps.get("analyzer")
        if not step:
            return

        if not step.is_valid():
            self.notify_warning("Please select an analyzer")
            return

        if step.save_state():
            self.stepper.next()

    def _on_next_columns(self) -> None:
        """Handle Next from column mapping step."""
        step = self.steps.get("columns")
        if not step:
            return

        if not step.is_valid():
            self.notify_warning("Please map all required columns")
            return

        if step.save_state():
            self.stepper.next()

    def _on_next_params(self) -> None:
        """Handle Next from parameters step."""
        step = self.steps.get("params")
        if not step:
            return

        if step.save_state():
            self.stepper.next()
