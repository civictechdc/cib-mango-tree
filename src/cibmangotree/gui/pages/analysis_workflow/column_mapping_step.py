import polars as pl
from nicegui import ui

from cibmangotree.analyzer_interface import (
    column_automap,
    get_data_type_compatibility_score,
)
from cibmangotree.gui.session import GuiSession
from cibmangotree.gui.theme import (
    COL_FULL,
    COL_STEP_BODY,
    CSS_MAP_SELECT,
    MAP_SELECT,
    STYLE_CENTERED,
    STYLE_MAP_CELL,
    STYLE_MAP_HEAD,
    STYLE_MAP_HEADER,
    STYLE_MAP_LABEL,
    STYLE_MAP_ROW,
    STYLE_MAP_SCROLL,
    STYLE_MAP_SELECT,
    STYLE_MAP_TABLE,
    STYLE_PREVIEW_BODY,
    STYLE_STEP_TITLE,
    TEXT_MUTED,
    TEXT_SM_NEGATIVE,
    gui_props,
)


class ColumnMappingStep:
    """Step 2: Map user columns to analyzer input columns."""

    def __init__(self, session: GuiSession):
        self.session = session
        self.column_dropdowns: dict = {}
        self.preview_container = None

    @ui.refreshable_method
    def render(self) -> None:
        """Render the step content with column cards and preview."""
        analyzer = self.session.selected_analyzer
        project = self.session.current_project

        if not analyzer:
            ui.label("Please select an analyzer first").classes(TEXT_MUTED)
            return

        if not project:
            ui.label("No project selected").classes(TEXT_MUTED)
            return

        input_columns = analyzer.input.columns
        user_columns = project.columns

        draft_column_mapping = column_automap(user_columns, input_columns)

        ui.add_css(CSS_MAP_SELECT)
        with ui.column().classes(COL_STEP_BODY).style(STYLE_CENTERED):
            ui.label("Map Your Data Columns to the Labels").style(STYLE_STEP_TITLE)
            ui.label(
                "For each label, choose the column from your file that matches it."
            ).style(STYLE_PREVIEW_BODY)

            with ui.element("div").style(STYLE_MAP_SCROLL):
                with ui.element("div").style(STYLE_MAP_TABLE):
                    with ui.row().style(STYLE_MAP_HEADER):
                        for input_col in input_columns:
                            self._build_column_head(
                                input_col, user_columns, draft_column_mapping
                            )
                    self.preview_container = ui.column().classes(COL_FULL)
                    self._update_preview()

    def _build_column_head(self, input_col, user_columns, draft_column_mapping) -> None:
        """Build one mapped column: label, then the file-column menu."""
        with ui.column().style(STYLE_MAP_HEAD):
            ui.label(input_col.human_readable_name_or_fallback()).style(STYLE_MAP_LABEL)

            compatible_columns = [
                user_col
                for user_col in user_columns
                if get_data_type_compatibility_score(
                    input_col.data_type, user_col.data_type
                )
                is not None
            ]
            if compatible_columns:
                selectable_columns = compatible_columns
            else:
                selectable_columns = list(user_columns)

            dropdown_options = {
                f"{user_col.name}": user_col.name for user_col in selectable_columns
            }

            default_value = None
            if input_col.name in draft_column_mapping:
                mapped_col_name = draft_column_mapping[input_col.name]
                default_value = next(
                    (k for k, v in dropdown_options.items() if v == mapped_col_name),
                    None,
                )

            warning = None
            if not compatible_columns and user_columns:
                warning = ui.label(
                    "No column matched this type. Choose one manually."
                ).classes(TEXT_SM_NEGATIVE)
                warning.set_visibility(default_value is None)

            def on_mapping_change() -> None:
                if warning is not None:
                    warning.set_visibility(not dropdown.value)
                self._update_preview()

            dropdown = (
                ui.select(
                    options=list(dropdown_options.keys()),
                    value=default_value,
                    on_change=on_mapping_change,
                )
                .props(gui_props.map_select)
                .classes(MAP_SELECT)
                .style(STYLE_MAP_SELECT)
            )

            self.column_dropdowns[input_col.name] = (dropdown, dropdown_options)

    def _build_preview_df(self) -> pl.DataFrame:
        """Build preview DataFrame with currently mapped columns."""
        analyzer = self.session.selected_analyzer
        project = self.session.current_project

        if not analyzer or not project:
            return pl.DataFrame()

        current_mapping = {}
        for input_col_name, (dropdown, options) in self.column_dropdowns.items():
            if dropdown.value:
                current_mapping[input_col_name] = options[dropdown.value]

        tmp_col = list(project.column_dict.values())[0]
        N_PREVIEW_ROWS = min(5, tmp_col.data.len())

        preview_data = {}
        for analyzer_col in analyzer.input.columns:
            col_name = analyzer_col.human_readable_name_or_fallback()
            user_col_name = current_mapping.get(analyzer_col.name)

            if user_col_name and user_col_name in project.column_dict:
                user_col = project.column_dict[user_col_name]
                preview_data[col_name] = user_col.head(
                    N_PREVIEW_ROWS
                ).apply_semantic_transform()
            else:
                preview_data[col_name] = [None] * N_PREVIEW_ROWS

        return pl.DataFrame(preview_data)

    def _update_preview(self) -> None:
        """Rebuild preview when dropdown changes."""
        if self.preview_container is None:
            return

        self.preview_container.clear()
        with self.preview_container:
            preview_df = self._build_preview_df()
            for record in preview_df.iter_rows(named=True):
                with ui.row().style(STYLE_MAP_ROW):
                    for column_name in preview_df.columns:
                        value = record[column_name]
                        shown = "" if value is None else str(value)
                        ui.label(shown).style(STYLE_MAP_CELL)

    def is_valid(self) -> bool:
        """Check if all required columns are mapped."""
        analyzer = self.session.selected_analyzer
        if not analyzer:
            return False

        required_columns = [col.name for col in analyzer.input.columns]
        mapped_columns = [
            col_name
            for col_name, (dropdown, _) in self.column_dropdowns.items()
            if dropdown.value
        ]

        return all(col in mapped_columns for col in required_columns)

    def save_state(self) -> bool:
        """Save column mapping to session."""
        final_mapping = {}
        for input_col_name, (dropdown, options) in self.column_dropdowns.items():
            if dropdown.value:
                final_mapping[input_col_name] = options[dropdown.value]

        self.session.column_mapping = final_mapping
        return True
