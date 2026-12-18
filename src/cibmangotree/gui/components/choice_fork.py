from typing import Callable

from nicegui import ui

from cibmangotree.gui.theme import (
    ROW_GAP_4,
    SPACING_MB_6,
    STYLE_FORK_PROMPT,
)


def two_button_choice_fork_content(
    prompt: str,
    left_button_label: str,
    left_button_on_click: Callable[[], None],
    right_button_label: str,
    right_button_on_click: Callable[[], None],
    left_button_icon: str | None = None,
    right_button_icon: str | None = None,
    left_button_color: str = "primary",
    right_button_color: str = "primary",
    left_button_props: str | None = None,
) -> None:
    ui.label(prompt).classes(SPACING_MB_6).style(STYLE_FORK_PROMPT)

    with ui.row().classes(ROW_GAP_4):
        left = ui.button(
            left_button_label,
            on_click=left_button_on_click,
            icon=left_button_icon,
            color=left_button_color,
        )
        if left_button_props:
            left.props(left_button_props)
        ui.button(
            right_button_label,
            on_click=right_button_on_click,
            icon=right_button_icon,
            color=right_button_color,
        )
