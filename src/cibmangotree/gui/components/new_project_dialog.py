from nicegui import ui

from cibmangotree.gui.session import GuiSession
from cibmangotree.gui.theme import (
    ROW_WELCOME_ACTIONS,
    STYLE_ACCENT_BUTTON,
    STYLE_DIALOG_LABEL,
    STYLE_DIALOG_TITLE,
    STYLE_NEW_PROJECT_CARD,
    WIDTH_FULL,
    gui_props,
)


class NewProjectDialog(ui.dialog):
    """
    Inline dialog for creating a new project.

    Displays a project name input field with validation.
    On "Next", sets session.new_project_name and submits the dialog
    with the validated name.
    """

    def __init__(self, session: GuiSession) -> None:
        super().__init__()

        self.session = session

        with self, ui.card().style(STYLE_NEW_PROJECT_CARD):
            ui.label("Create New Project").style(STYLE_DIALOG_TITLE)
            ui.label("Project Name").style(STYLE_DIALOG_LABEL)

            self.name_input = ui.input(
                placeholder="e.g. Twitter-2018-dataset",
                validation={
                    "Name is required": lambda value: bool(value and value.strip()),
                },
            ).classes(WIDTH_FULL)
            self.name_input.props(gui_props.autofocus)
            self.name_input.on("keydown.enter", self._handle_next)

            with ui.row().classes(ROW_WELCOME_ACTIONS):
                ui.button("Cancel", on_click=self._handle_cancel, color="cancel").props(
                    gui_props.outline
                )
                ui.button("Next", on_click=self._handle_next, color="accent").style(
                    STYLE_ACCENT_BUTTON
                )

    def _handle_cancel(self) -> None:
        self.submit(None)

    def _handle_next(self) -> None:
        name = self.name_input.value
        if not name or not name.strip():
            ui.notify(
                "Please enter a project name",
                type="warning",
                color="warning",
            )
            return

        self.session.new_project_name = name.strip()
        self.submit(self.session.new_project_name)
