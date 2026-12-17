from collections.abc import Callable

from nicegui import ui

from cibmangotree.analyzer_interface import (
    AnalyzerParam,
    ChoiceParam,
    IntegerParam,
    ParamValue,
    TimeBinningValue,
)
from cibmangotree.analyzers.ngrams.ngrams_base.interface import (
    PARAM_MAX_N,
    PARAM_MIN_N,
)
from cibmangotree.gui.theme import (
    CARD_PARAM,
    CSS_PHRASE_SELECT,
    ICON_INFO,
    PHRASE_SELECT,
    ROW_CENTERED,
    ROW_CENTERED_GAP,
    ROW_GAP_MT,
    ROW_WRAP_CENTER,
    STYLE_DIALOG_TITLE,
    STYLE_PHRASE_BODY,
    STYLE_PHRASE_CAPTION,
    STYLE_PHRASE_CARD,
    STYLE_PHRASE_END,
    STYLE_PHRASE_RANGE,
    STYLE_PHRASE_SCALE,
    STYLE_PHRASE_SELECT,
    STYLE_PHRASE_SLIDER,
    TEXT_BOLD,
    TEXT_MUTED,
    TEXT_TOOLTIP_BODY,
    WIDTH_AMOUNT,
    WIDTH_FULL_MT_2,
    WIDTH_TOOLTIP,
    WIDTH_UNIT_SELECT,
    gui_props,
)


class AnalysisParamsCard:
    """
    Card component for configuring analyzer parameters.

    Displays each parameter as an individual card, matching the visual style
    of the column picker cards for consistent UX.
    """

    def __init__(
        self,
        params: list[AnalyzerParam],
        default_values: dict[str, ParamValue],
        *,
        on_change: Callable[[], None] | None = None,
    ):
        """
        Initialize the analysis parameters card.

        Args:
            params: List of analyzer parameter specifications
            default_values: Dictionary of default parameter values
            on_change: Called when a time-binning amount or unit changes
        """
        self.params = params
        self.default_values = default_values
        self._on_change = on_change
        self.param_widgets: dict[str, tuple] = {}
        self._syncing = False

        # Build the card UI
        self._build_card()

    def _build_card(self):
        """Build the parameter configuration cards in a flex-wrap row."""
        if not self.params:
            with ui.column().classes(ROW_CENTERED):
                ui.label("This analyzer has no configurable parameters.").classes(
                    TEXT_MUTED
                )
            return

        phrase_ids = {PARAM_MIN_N, PARAM_MAX_N}
        by_id = {param.id: param for param in self.params}
        remaining = self.params
        if phrase_ids <= by_id.keys():
            self._build_phrase_length(by_id[PARAM_MIN_N], by_id[PARAM_MAX_N])
            remaining = [param for param in self.params if param.id not in phrase_ids]

        if not remaining:
            return

        with ui.row().classes(ROW_WRAP_CENTER):
            for param in remaining:
                self._build_param_card(param)

    def _build_phrase_length(
        self, minimum: AnalyzerParam, maximum: AnalyzerParam
    ) -> None:
        """One range for the shortest and longest repeated phrase."""
        min_type = minimum.type
        max_type = maximum.type
        if not isinstance(min_type, IntegerParam) or not isinstance(
            max_type, IntegerParam
        ):
            self._build_param_card(minimum)
            self._build_param_card(maximum)
            return

        low = min_type.min
        high = max_type.max
        min_value = self.default_values.get(minimum.id, minimum.default)
        max_value = self.default_values.get(maximum.id, maximum.default)
        if not isinstance(min_value, int):
            min_value = low
        if not isinstance(max_value, int):
            max_value = high

        options = {
            amount: "1 word" if amount == 1 else f"{amount} words"
            for amount in range(low, high + 1)
        }

        ui.add_css(CSS_PHRASE_SELECT)
        with ui.card().style(STYLE_PHRASE_CARD):
            ui.label("Phrase length").style(STYLE_DIALOG_TITLE)
            ui.label(
                "Choose how many words long a repeated phrase can be. "
                "Shorter phrases find more matches. "
                "Longer phrases find more exact copying."
            ).style(STYLE_PHRASE_BODY)
            with ui.row().style(STYLE_PHRASE_RANGE):
                with ui.column().style(STYLE_PHRASE_END):
                    ui.label("Min").style(STYLE_PHRASE_CAPTION)
                    min_select = (
                        ui.select(
                            options,
                            value=min_value,
                            on_change=self._phrase_from_selects,
                        )
                        .props(gui_props.phrase_select)
                        .classes(PHRASE_SELECT)
                        .style(STYLE_PHRASE_SELECT)
                    )
                with ui.column().style(STYLE_PHRASE_SLIDER):
                    self._phrase_range = ui.range(
                        min=low,
                        max=high,
                        step=1,
                        value={"min": min_value, "max": max_value},
                        on_change=self._phrase_from_range,
                    )
                    with ui.row().style(STYLE_PHRASE_SCALE):
                        ui.label(str(low)).style(STYLE_PHRASE_CAPTION)
                        ui.label(str(high)).style(STYLE_PHRASE_CAPTION)
                with ui.column().style(STYLE_PHRASE_END):
                    ui.label("Max").style(STYLE_PHRASE_CAPTION)
                    max_select = (
                        ui.select(
                            options,
                            value=max_value,
                            on_change=self._phrase_from_selects,
                        )
                        .props(gui_props.phrase_select)
                        .classes(PHRASE_SELECT)
                        .style(STYLE_PHRASE_SELECT)
                    )

        self._phrase_min_select = min_select
        self._phrase_max_select = max_select
        self.param_widgets[minimum.id] = ("integer", min_select)
        self.param_widgets[maximum.id] = ("integer", max_select)

    def _phrase_from_range(self, _event=None) -> None:
        if self._syncing or self._phrase_range.value is None:
            return
        self._syncing = True
        self._phrase_min_select.value = int(self._phrase_range.value["min"])
        self._phrase_max_select.value = int(self._phrase_range.value["max"])
        self._syncing = False

    def _phrase_from_selects(self, _event=None) -> None:
        if self._syncing:
            return
        low = int(self._phrase_min_select.value)
        high = int(self._phrase_max_select.value)
        if low > high:
            high = low
            self._phrase_max_select.value = high
        current = self._phrase_range.value or {}
        if int(current.get("min", -1)) == low and int(current.get("max", -1)) == high:
            return
        self._syncing = True
        self._phrase_range.value = {"min": low, "max": high}
        self._syncing = False

    def _build_param_card(self, param: AnalyzerParam):
        """Build an individual card for a single parameter."""
        with ui.card().classes(CARD_PARAM):
            with ui.row().classes(ROW_CENTERED_GAP):
                ui.label(param.print_name).classes(TEXT_BOLD)
                if param.description:
                    with ui.icon("info").classes(ICON_INFO):
                        with ui.tooltip().classes(WIDTH_TOOLTIP):
                            ui.label(param.description).classes(TEXT_TOOLTIP_BODY)

            param_type = param.type
            default_value = self.default_values.get(param.id)

            if param_type.type == "integer":
                self._build_integer_control(param, param_type, default_value)
            elif param_type.type == "choice":
                self._build_choice_control(param, param_type, default_value)
            elif param_type.type == "time_binning":
                self._build_time_binning_control(param, default_value)

    def _build_integer_control(
        self,
        param: AnalyzerParam,
        param_type: IntegerParam,
        default_value: ParamValue | None,
    ):
        """Build integer parameter control."""
        int_default = default_value if isinstance(default_value, int) else None
        number_input = ui.number(
            value=int_default if int_default is not None else param_type.min,
            min=param_type.min,
            max=param_type.max,
            step=1,
            precision=0,
            validation={
                f"Must be at least {param_type.min}": lambda v: v >= param_type.min,
                f"Must be at most {param_type.max}": lambda v: v <= param_type.max,
            },
        ).classes(WIDTH_FULL_MT_2)

        self.param_widgets[param.id] = ("integer", number_input)

    def _build_choice_control(
        self,
        param: AnalyzerParam,
        param_type: ChoiceParam,
        default_value: ParamValue | None,
    ):
        """Build labeled single-choice control."""
        options = {opt.value: opt.label for opt in param_type.options}
        allowed = set(options)
        if isinstance(default_value, str) and default_value in allowed:
            selected = default_value
        else:
            selected = param_type.options[0].value

        select = ui.select(
            options,
            value=selected,
            on_change=self._notify_change,
        ).classes(WIDTH_FULL_MT_2)

        self.param_widgets[param.id] = ("choice", select)

    def _build_time_binning_control(
        self, param: AnalyzerParam, default_value: ParamValue | None
    ):
        """Build time binning parameter control."""
        tb_default = (
            default_value if isinstance(default_value, TimeBinningValue) else None
        )
        with ui.row().classes(ROW_GAP_MT):
            unit_select = ui.select(
                {
                    "year": "Year",
                    "month": "Month",
                    "week": "Week",
                    "day": "Day",
                    "hour": "Hour",
                    "minute": "Minute",
                    "second": "Second",
                },
                value=tb_default.unit if tb_default else "day",
                on_change=self._notify_change,
            ).classes(WIDTH_UNIT_SELECT)

            amount_input = ui.number(
                value=tb_default.amount if tb_default else 1,
                min=1,
                max=1000,
                step=1,
                precision=0,
                validation={
                    "Must be at least 1": lambda v: v >= 1,
                    "Cannot exceed 1000": lambda v: v <= 1000,
                },
                on_change=self._notify_change,
            ).classes(WIDTH_AMOUNT)

        self.param_widgets[param.id] = ("time_binning", unit_select, amount_input)

    def _notify_change(self, _event=None) -> None:
        if self._on_change is not None:
            self._on_change()

    def get_param_values(self) -> dict[str, ParamValue]:
        """
        Retrieve current parameter values from the UI controls.

        Returns:
            Dictionary mapping parameter IDs to their values
        """
        param_values = {}

        for param_id, widgets in self.param_widgets.items():
            param_type = widgets[0]

            if param_type == "integer":
                number_input = widgets[1]
                param_values[param_id] = int(number_input.value)

            elif param_type == "choice":
                select = widgets[1]
                param_values[param_id] = str(select.value)

            elif param_type == "time_binning":
                unit_toggle = widgets[1]
                amount_input = widgets[2]
                param_values[param_id] = TimeBinningValue(
                    unit=unit_toggle.value, amount=int(amount_input.value)
                )

        return param_values
