from cibmangotree.gui.base import GuiPage
from cibmangotree.gui.components.choice_fork import two_button_choice_fork_content
from cibmangotree.gui.routes import gui_routes
from cibmangotree.gui.session import GuiSession
from cibmangotree.gui.theme import gui_props


class SelectAnalyzerForkPage(GuiPage):
    """A forking page with two buttons for either advancing to start a new analysis or selecting an old one"""

    def __init__(self, session: GuiSession):
        super().__init__(
            session=session,
            route=gui_routes.select_analyzer_fork,
            title=(
                session.current_project.display_name
                if session.current_project is not None
                else ""
            ),
            show_back_button=True,
            back_route=gui_routes.root,
            show_footer=True,
        )

    def on_exit(self) -> None:
        self.session.reset_analysis_workflow()

    def _start_new_test(self) -> None:
        self.session.reset_analysis_workflow()
        self.navigate_to(gui_routes.configure_analysis)

    def render_content(self):
        # Main content area - centered vertically
        with self.centered_content():
            two_button_choice_fork_content(
                prompt="What do you want to do next?",
                left_button_label="Review a Previous Test",
                left_button_on_click=lambda: self.navigate_to(
                    gui_routes.select_previous_analyzer
                ),
                left_button_color="secondary",
                left_button_props=gui_props.outline,
                right_button_label="Start a New Test",
                right_button_on_click=self._start_new_test,
                right_button_color="accent",
            )
