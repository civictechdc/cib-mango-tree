import textwrap

from nicegui import ui

from cibmangotree.gui.session import GuiSession
from cibmangotree.gui.theme import (
    COL_ANALYZER_COPY,
    STYLE_ANALYZER_CARD,
    STYLE_ANALYZER_CARD_ON,
    STYLE_ANALYZER_CAROUSEL,
    STYLE_ANALYZER_DETAILS,
    STYLE_ANALYZER_EYEBROW,
    STYLE_ANALYZER_HEADER,
    STYLE_ANALYZER_HEADER_ON,
    STYLE_ANALYZER_ITEM,
    STYLE_ANALYZER_ITEMS,
    STYLE_ANALYZER_ROW,
    STYLE_ANALYZER_SECTION,
    STYLE_ANALYZER_SUB,
    STYLE_ANALYZER_TITLE,
    STYLE_CAROUSEL_ARROW,
    STYLE_RADIO,
    STYLE_RADIO_ON,
    STYLE_STEP_TITLE,
    TEXT_MUTED,
    gui_props,
)

_PANEL_SECTIONS = ("COUNTS", "LANGUAGES")
_CAROUSEL_STEP_PX = 404


def _panel_sections(long: str | None) -> dict[str, list[str]]:
    sections: dict[str, list[str]] = {}
    current: str | None = None
    for raw in textwrap.dedent(long or "").splitlines():
        line = raw.strip()
        if not line:
            continue
        heading = line.rstrip(":").upper()
        if heading in _PANEL_SECTIONS and not line.startswith("-"):
            current = heading
            sections.setdefault(current, [])
            continue
        if current is None:
            continue
        sections[current].append(line.removeprefix("- ").strip())
    return {label: items for label, items in sections.items() if items}


class AnalyzerSelectionStep:
    """Step 1: Select analyzer from available options."""

    def __init__(self, session: GuiSession):
        self.session = session
        self._selected_name: str | None = None
        self._cards: dict[str, tuple] = {}

    @ui.refreshable_method
    def render(self) -> None:
        """Render the step content."""
        analyzers = self.session.app.context.suite.primary_anlyzers

        if not analyzers:
            ui.label("No analyzers available").classes(TEXT_MUTED)
            return

        self._cards = {}
        ui.label("Select Test").style(STYLE_STEP_TITLE)
        with ui.element("div").style(STYLE_ANALYZER_CAROUSEL):
            ui.button(
                icon="chevron_left",
                on_click=lambda: self._scroll_carousel(row.id, -_CAROUSEL_STEP_PX),
                color=None,
            ).props(gui_props.carousel_prev).style(STYLE_CAROUSEL_ARROW)
            row = ui.element("div").style(STYLE_ANALYZER_ROW)
            with row:
                for analyzer in analyzers:
                    self._add_card(
                        analyzer.name,
                        analyzer.short_description,
                        analyzer.long_description,
                    )
            ui.button(
                icon="chevron_right",
                on_click=lambda: self._scroll_carousel(row.id, _CAROUSEL_STEP_PX),
                color=None,
            ).props(gui_props.carousel_next).style(STYLE_CAROUSEL_ARROW)

    @staticmethod
    def _scroll_carousel(element_id: int, delta: int) -> None:
        ui.run_javascript(
            f"document.getElementById('c{element_id}')"
            f"?.scrollBy({{left: {delta}, behavior: 'smooth'}})"
        )

    def _add_card(self, name: str, short: str, long: str | None) -> None:
        shell = ui.column().style(STYLE_ANALYZER_CARD)
        shell.on("click", lambda _event, selected=name: self._select(selected))
        with shell:
            header = ui.row().style(STYLE_ANALYZER_HEADER)
            with header:
                with ui.column().classes(COL_ANALYZER_COPY):
                    ui.button(
                        name,
                        on_click=lambda selected=name: self._select(selected),
                        color=None,
                    ).props(gui_props.analyzer_title).style(STYLE_ANALYZER_TITLE)
                    ui.label(short or "").style(STYLE_ANALYZER_SUB)
                icon = ui.icon("radio_button_unchecked").style(STYLE_RADIO)
            self._add_details(long)
        self._cards[name] = (shell, header, icon)
        if name == self._selected_name:
            self._paint(name, True)

    def _select(self, name: str) -> None:
        self._selected_name = name
        for card_name in self._cards:
            self._paint(card_name, card_name == name)

    def _paint(self, name: str, selected: bool) -> None:
        shell, header, icon = self._cards[name]
        shell.style(STYLE_ANALYZER_CARD_ON if selected else STYLE_ANALYZER_CARD)
        header.style(STYLE_ANALYZER_HEADER_ON if selected else STYLE_ANALYZER_HEADER)
        icon.set_name("check_circle" if selected else "radio_button_unchecked")
        icon.style(STYLE_RADIO_ON if selected else STYLE_RADIO)

    def _add_details(self, long: str | None) -> None:
        sections = _panel_sections(long)
        if not sections:
            details = textwrap.dedent(long or "").strip()
            if details:
                ui.markdown(details).style(STYLE_ANALYZER_DETAILS)
            return
        with ui.column().style(STYLE_ANALYZER_DETAILS):
            for label in _PANEL_SECTIONS:
                items = sections.get(label, [])
                if not items:
                    continue
                with ui.row().style(STYLE_ANALYZER_SECTION):
                    ui.label(label).style(STYLE_ANALYZER_EYEBROW)
                    with ui.column().style(STYLE_ANALYZER_ITEMS):
                        for item in items:
                            ui.label(item).style(STYLE_ANALYZER_ITEM)

    def is_valid(self) -> bool:
        """Check if an analyzer is selected."""
        return self._selected_name is not None

    def save_state(self) -> bool:
        """Save selection to session. Returns True if successful."""
        if not self._selected_name:
            return False

        analyzers = self.session.app.context.suite.primary_anlyzers
        selected_analyzer = next(
            (a for a in analyzers if a.name == self._selected_name), None
        )

        if not selected_analyzer:
            return False

        self.session.selected_analyzer = selected_analyzer
        self.session.selected_analyzer_name = self._selected_name
        return True
