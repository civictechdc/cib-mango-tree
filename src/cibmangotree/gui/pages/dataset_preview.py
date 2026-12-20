from io import BytesIO
from traceback import format_exc
from typing import cast

from nicegui import run, ui

from cibmangotree.gui.base import GuiPage
from cibmangotree.gui.components.import_options import ImportOptionsDialog
from cibmangotree.gui.routes import gui_routes
from cibmangotree.gui.session import GuiSession
from cibmangotree.gui.theme import (
    COL_CONTENT_START,
    COL_FULL_GAP_2,
    CSS_PREVIEW_GRID,
    PREVIEW_GRID_TABLE,
    ROW_END,
    STYLE_ACCENT_BUTTON,
    STYLE_CONTENT_WIDE_PAD_1,
    STYLE_DIALOG_TITLE,
    STYLE_PREVIEW_BODY,
    TEXT_SM,
    gui_props,
)
from cibmangotree.importing.csv import CSVImporter
from cibmangotree.importing.excel import ExcelImporter

importers = [CSVImporter(), ExcelImporter()]


class PreviewDatasetPage(GuiPage):
    """
    Data preview page showing a sample of the imported dataset.

    Allows users to:
    1. View first 5 rows of data with column info
    2. Adjust import options (delimiter, encoding, etc.)
    3. Confirm and create project with imported data
    """

    def __init__(self, session: GuiSession):
        super().__init__(
            session=session,
            route=gui_routes.preview_dataset,
            title="Data Preview",
            show_back_button=True,
            back_route=gui_routes.import_dataset,
            show_footer=True,
        )

    def requires_exit_confirmation(self) -> bool:
        return self.session.selected_file is not None

    def get_exit_confirmation_message(self) -> str:
        return "No project has been created yet. Leave anyway?"

    def on_exit(self) -> None:
        self.session.reset_project_workflow()

    def _selected_file_does_not_exists(self) -> bool:
        return (
            not self.session.selected_file_content_type
            or not self.session.selected_file
            or not self.session.selected_file_name
        )

    def render_content(self) -> None:
        # Validate file is selected
        if self._selected_file_does_not_exists():
            self.notify_warning("No file selected. Redirecting...")
            self.navigate_to(gui_routes.import_dataset)
            return

        # Auto-detect importer
        importer = None
        for imp in importers:
            if imp.suggest(cast(str, self.session.selected_file_content_type)):
                importer = imp
                break

        if not importer:
            self.notify_error("Could not detect file format")
            self.navigate_to(gui_routes.import_dataset)
            return

        # Initialize import session and load preview
        try:
            import_session = importer.init_session(
                cast(BytesIO, self.session.selected_file)
            )
            if not import_session:
                raise ValueError("Failed to initialize import session")

            # Store session for later use
            self.session.import_session = import_session

            N_ROWS_FOR_PREVIEW = 5
            import_preview = import_session.load_preview(n_records=N_ROWS_FOR_PREVIEW)

            # Container for dynamic preview updates
            data_preview_container = None

            # Retry callback for import options dialog
            async def handle_retry(updated_session):
                """Handle retry from import options dialog."""
                if data_preview_container is None:
                    return

                nonlocal import_preview

                try:
                    # Update session in GuiSession
                    self.session.import_session = updated_session

                    # Reload preview with new settings
                    import_preview = updated_session.load_preview(
                        n_records=N_ROWS_FOR_PREVIEW
                    )

                    # Clear and rebuild data preview
                    data_preview_container.clear()
                    with data_preview_container:
                        self._make_preview_grid(import_preview)

                    self.notify_success("Preview updated successfully!")

                except Exception:
                    self.notify_error(
                        "Could not load the preview with these settings. "
                        "Please adjust the import options and try again."
                    )
                    print(f"Retry import error:\n{format_exc()}")

            # Open import options dialog
            async def open_import_options():
                if (
                    self.session.import_session is None
                    or self._selected_file_does_not_exists()
                ):
                    return

                dialog = ImportOptionsDialog(
                    import_session=self.session.import_session,
                    selected_file=cast(BytesIO, self.session.selected_file),
                    on_retry=handle_retry,
                )
                await dialog

            # Import and create project
            proceed_button: ui.button | None = None

            async def import_data_create_project():
                if proceed_button is not None:
                    proceed_button.props(gui_props.loading)
                    proceed_button.disable()
                try:
                    # Create project using session data
                    project = await run.io_bound(
                        self.session.app.create_project,
                        name=(
                            self.session.new_project_name
                            if self.session.new_project_name is not None
                            else ""
                        ),
                        importer_session=self.session.import_session,
                        dataset_name=self.session.selected_file_name,
                    )

                    # Store project in session
                    self.session.current_project = project
                    self.session.project_just_created = True

                    # Navigate to analyzer selection
                    self.navigate_to(gui_routes.configure_analysis)

                except Exception:
                    self.notify_error(
                        "Could not create the project from this dataset. "
                        "Please check the import options and try again."
                    )
                    print(f"Project creation error:\n{format_exc()}")
                    if proceed_button is not None:
                        proceed_button.props(remove=gui_props.loading)
                        proceed_button.enable()

            # Main content area - centered
            ui.add_css(CSS_PREVIEW_GRID)
            with self.centered_content(
                style=STYLE_CONTENT_WIDE_PAD_1, classes=COL_CONTENT_START
            ):
                # Data Preview (with container for dynamic updates)
                data_preview_container = ui.column().classes(COL_FULL_GAP_2)
                with data_preview_container:
                    self._make_preview_grid(import_preview)

                with ui.row().classes(ROW_END):
                    ui.button(
                        "There's Something Wrong",
                        color="dark",
                        on_click=open_import_options,
                    ).props(gui_props.no_caps).props(gui_props.outline).props(
                        gui_props.unelevated
                    ).style(
                        STYLE_ACCENT_BUTTON
                    )

                    proceed_button = (
                        ui.button(
                            "Proceed",
                            color="accent",
                            on_click=import_data_create_project,
                        )
                        .props(gui_props.no_caps)
                        .props(gui_props.unelevated)
                        .style(STYLE_ACCENT_BUTTON)
                    )

        except Exception:
            self.notify_error(
                "Could not read this file. Please check that it is a valid "
                "CSV or Excel file and try again."
            )
            print(f"Preview error:\n{format_exc()}")
            self.navigate_to(gui_routes.import_dataset)
            return

    def _make_preview_grid(self, data_frame):
        """
        Render preview data grid with column information.

        Args:
            data_frame: Polars DataFrame containing preview data
        """
        ui.label("Data Preview (first 5 rows)").style(STYLE_DIALOG_TITLE)
        ui.label(
            "The table below shows the first five rows of your imported dataset. "
            "Please review to ensure that it matches your original dataset. "
            "Your column headers should appear in the first row."
        ).style(STYLE_PREVIEW_BODY)

        ui.label(f"No. detected columns: {len(data_frame.columns)}").classes(TEXT_SM)

        # Display data grid
        ui.aggrid.from_polars(
            data_frame, theme="quartz", auto_size_columns=False
        ).classes(PREVIEW_GRID_TABLE)
