from datetime import datetime

from nicegui import ui

from cibmangotree.gui.base import GuiPage
from cibmangotree.gui.components import NewProjectDialog
from cibmangotree.gui.routes import gui_routes
from cibmangotree.gui.session import GuiSession
from cibmangotree.gui.theme import (
    COL_WELCOME,
    COL_WELCOME_COPY,
    HEAD_HTML_STICKY_TABLE,
    ROW_ACTIONS,
    ROW_WELCOME_ACTIONS,
    ROW_WELCOME_HEAD,
    SPACING_MB_4,
    STYLE_LOGO_MARK,
    STYLE_WELCOME_CREATE,
    STYLE_WELCOME_DELETE,
    STYLE_WELCOME_LOGO_ROW,
    STYLE_WELCOME_PAGE,
    STYLE_WELCOME_SUB,
    STYLE_WELCOME_TITLE,
    TABLE_PROJECTS,
    TEXT_NEGATIVE_MB_6,
    gui_props,
)
from cibmangotree.gui.utils import with_spinner

_COLUMNS = [
    {
        "name": "project_name",
        "label": "Project name",
        "field": "project_name",
        "align": "left",
        "sortable": True,
    },
    {
        "name": "dataset",
        "label": "Dataset",
        "field": "dataset",
        "align": "left",
        "sortable": True,
    },
    {
        "name": "date_created",
        "label": "Created",
        "field": "date_created",
        "align": "left",
        "sortable": True,
        ":sort": "(a, b, rowA, rowB) => (rowA.date_created_ts ?? 0) - (rowB.date_created_ts ?? 0)",
    },
    {
        "name": "date_modified",
        "label": "Last modified",
        "field": "date_modified",
        "align": "left",
        "sortable": True,
        ":sort": "(a, b, rowA, rowB) => (rowA.date_modified_ts ?? 0) - (rowB.date_modified_ts ?? 0)",
    },
]


class StartPage(GuiPage):
    """
    Main/home page of the application.

    Displays a project overview table with actions for creating,
    opening, and deleting projects.
    """

    def __init__(self, session: GuiSession):
        super().__init__(
            session=session,
            route="/",
            title="CIB Mango Tree",
            show_back_button=False,
            show_footer=True,
        )

        self._table: ui.table | None = None
        self._delete_button: ui.button | None = None

    def render_content(self) -> None:
        ui.add_head_html(HEAD_HTML_STICKY_TABLE)

        with self.centered_content(style=STYLE_WELCOME_PAGE, classes=COL_WELCOME):
            with ui.row().style(STYLE_WELCOME_LOGO_ROW):
                ui.html(self._load_svg_icon("welcome_mark"), sanitize=False).style(
                    STYLE_LOGO_MARK
                )

            with ui.row().classes(ROW_WELCOME_HEAD):
                with ui.column().classes(COL_WELCOME_COPY):
                    ui.label("Your Projects").style(STYLE_WELCOME_TITLE)
                    ui.label(
                        "Get started by creating a new project or by selecting a previous project"
                    ).style(STYLE_WELCOME_SUB)
                with ui.row().classes(ROW_WELCOME_ACTIONS):
                    self._delete_button = ui.button(
                        "Delete",
                        on_click=with_spinner(self._handle_delete_project),
                        icon="delete",
                        color=None,
                    )
                    self._delete_button.style(STYLE_WELCOME_DELETE)
                    self._delete_button.props(gui_props.no_caps)
                    self._delete_button.props(gui_props.unelevated)
                    self._delete_button.props(gui_props.disable)
                    ui.button(
                        "Create New",
                        on_click=self._handle_create_new,
                        icon="add",
                        color="accent",
                    ).props(gui_props.no_caps).props(gui_props.unelevated).style(
                        STYLE_WELCOME_CREATE
                    )

            self._build_table()

    def _build_table(self) -> None:
        rows = self._build_rows()
        self._table = (
            ui.table(
                columns=_COLUMNS,
                rows=rows,
                row_key="project_id",
                selection="multiple",
            )
            .classes(TABLE_PROJECTS)
            .props(gui_props.table_sticky)
        )

        self._table.on("selection", self._on_selection_change)
        self._table.on("rowClick", self._on_row_click)

    def _build_rows(self) -> list[dict]:
        projects = self.session.app.list_projects()
        rows = []
        for proj in projects:
            rows.append(
                {
                    "project_id": proj.id,
                    "project_name": proj.display_name,
                    "dataset": proj.model.dataset_name or "—",
                    "date_created": self._format_timestamp(proj.model.create_timestamp),
                    "date_created_ts": proj.model.create_timestamp,
                    "date_modified": self._format_timestamp(
                        proj.model.modified_timestamp
                    ),
                    "date_modified_ts": proj.model.modified_timestamp,
                }
            )
        return rows

    @staticmethod
    def _format_timestamp(ts: float | None) -> str:
        if ts is not None:
            return datetime.fromtimestamp(ts).strftime("%b %d, %Y").replace(" 0", " ")
        return "Unknown"

    def _refresh_table(self) -> None:
        assert self._table is not None
        self._table.rows = self._build_rows()
        self._table.update()
        self._update_button_states()

    def _on_row_click(self, event) -> None:
        row = event.args[1]
        self._open_project_by_id(row["project_id"])

    def _on_selection_change(self, event) -> None:
        self._update_button_states()

    def _update_button_states(self) -> None:
        assert self._table is not None
        assert self._delete_button is not None
        has_selection = bool(self._table.selected)
        if has_selection:
            self._delete_button.props(remove=gui_props.disable)
        else:
            self._delete_button.props(gui_props.disable)

    async def _handle_create_new(self) -> None:
        dialog = NewProjectDialog(self.session)
        result = await dialog
        if result:
            self.navigate_to(gui_routes.import_dataset)

    def _open_project_by_id(self, project_id: str) -> None:
        projects = self.session.app.list_projects()
        project = next((p for p in projects if p.id == project_id), None)
        if project is None:
            self.notify_error("Project not found")
            self._refresh_table()
            return

        self.session.current_project = project
        self.session.project_loaded_from_storage = True
        self.navigate_to("/select_analyzer_fork")

    async def _handle_delete_project(self) -> None:
        assert self._table is not None
        if not self._table.selected:
            return
        selected_rows = list(self._table.selected)
        count = len(selected_rows)
        if count == 1:
            prompt = f"Delete project '{selected_rows[0]['project_name']}'?"
        else:
            prompt = f"Delete {count} projects?"

        with ui.dialog() as dialog, ui.card():
            ui.label(prompt).classes(SPACING_MB_4)
            ui.label("This action cannot be undone.").classes(TEXT_NEGATIVE_MB_6)
            with ui.row().classes(ROW_ACTIONS):
                ui.button(
                    "Cancel",
                    on_click=lambda: dialog.submit(False),
                    color="cancel",
                ).props(gui_props.outline)
                ui.button(
                    "Delete", on_click=lambda: dialog.submit(True), color="negative"
                )

        confirmed = await dialog
        if not confirmed:
            return

        projects_by_id = {p.id: p for p in self.session.app.list_projects()}
        deleted_names: list[str] = []
        errors: list[str] = []

        for row in selected_rows:
            project_id = row["project_id"]
            project_name = row["project_name"]
            project = projects_by_id.get(project_id)
            if project is None:
                errors.append(f"'{project_name}' not found")
                continue
            try:
                project.delete()
                deleted_names.append(project_name)
            except Exception as e:
                errors.append(f"'{project_name}': {e}")

        self._table.selected.clear()
        self._refresh_table()

        if errors:
            self.notify_error(f"Some deletions failed: {'; '.join(errors)}")
        elif len(deleted_names) == 1:
            self.notify_success(f"Project '{deleted_names[0]}' deleted")
        elif deleted_names:
            self.notify_success(f"Deleted {len(deleted_names)} projects")
