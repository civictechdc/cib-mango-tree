from asyncio import sleep
from multiprocessing import Manager
from queue import Empty
from traceback import format_exc

from nicegui import run, ui

from cibmangotree.app.analysis_context import AnalysisContext, AnalysisQueueMessage
from cibmangotree.gui.base import GuiPage
from cibmangotree.gui.routes import gui_routes
from cibmangotree.gui.session import GuiSession
from cibmangotree.gui.theme import (
    CARD_CONTENT,
    CARD_PROGRESS,
    COL_GAP_2,
    COL_STACK_MT_2,
    COL_STACK_MT_4,
    COL_STEP_BODY,
    ROW_GAP_MT_4,
    ROW_INLINE,
    STYLE_ACCENT_BUTTON,
    STYLE_CENTERED,
    STYLE_CLEAR,
    STYLE_PROGRESS_DIALOG,
    STYLE_STATUS_ACCENT,
    TEXT_DIALOG_HEADER,
    TEXT_ERROR_SM,
    TEXT_MUTED,
    TEXT_SM,
    TEXT_STATUS,
    TEXT_STEP_TITLE,
    TEXT_WEIGHT_MEDIUM,
    gui_props,
)

QUEUE_POLL_INTERVAL = 0.05

# Upper bound on messages handled per poll tick.
MAX_MESSAGES_PER_POLL = 500


class RunAnalysisStep:
    """Step 4: Execute the analysis with progress tracking."""

    def __init__(self, session: GuiSession, page: GuiPage):
        self.session = session
        self.page = page

    @ui.refreshable_method
    def render(self) -> None:
        """Render the configuration summary."""
        analyzer = self.session.selected_analyzer
        column_mapping = self.session.column_mapping
        params = self.session.analysis_params

        if not analyzer:
            ui.label("Please select an analyzer first").classes(TEXT_MUTED)
            return

        if not column_mapping:
            ui.label("Please map columns first").classes(TEXT_MUTED)
            return

        with ui.column().classes(COL_STEP_BODY).style(STYLE_CENTERED):
            ui.label("Configuration Summary").classes(TEXT_STEP_TITLE)

            with ui.card().classes(CARD_CONTENT):
                with ui.column().classes(COL_GAP_2):
                    ui.label(
                        f"Analyzer: {analyzer.name if analyzer else 'Not selected'}"
                    ).classes(TEXT_SM)
                    ui.label(
                        f"Columns: {len(column_mapping) if column_mapping else 0} mapped"
                    ).classes(TEXT_SM)
                    ui.label(
                        f"Parameters: {len(params) if params else 0} configured"
                    ).classes(TEXT_SM)

    def is_valid(self) -> bool:
        """Check if all prerequisites are configured."""
        return (
            self.session.selected_analyzer is not None
            and self.session.column_mapping is not None
            and self.session.analysis_params is not None
        )

    async def _start_analysis(self) -> None:
        """Opens dialog and runs the analysis in a separate process."""
        analyzer = self.session.selected_analyzer
        project = self.session.current_project

        if not analyzer or not project:
            self.page.notify_error("Missing analyzer or project")
            return

        column_mapping = self.session.column_mapping
        if not column_mapping or any(
            user_col_name not in project.column_dict
            for user_col_name in column_mapping.values()
        ):
            self.session.column_mapping = None
            self.page.notify_error("Please map columns first")
            self.render.refresh()
            return

        try:
            analysis = project.create_analysis(
                analyzer.id,
                column_mapping,
                self.session.analysis_params,
            )
        except Exception:
            self.page.notify_error(
                "Could not start the analysis. Please review your settings and try again."
            )
            print(f"Analysis creation error:\n{format_exc()}")
            return

        secondary_analyzers = (
            self.session.app.context.suite.find_toposorted_secondary_analyzers(analyzer)
        )
        secondary_analyzer_ids = [sec.id for sec in secondary_analyzers]

        manager = Manager()
        queue = manager.Queue()
        cancel_event = manager.Event()

        input_columns_data = {
            analyzer_col_name: (
                user_col_name,
                project.column_dict[user_col_name].semantic.semantic_name,
            )
            for analyzer_col_name, user_col_name in analysis.column_mapping.items()
        }

        with (
            ui.dialog().props(gui_props.persistent) as dialog,
            ui.card().classes(CARD_PROGRESS).style(STYLE_PROGRESS_DIALOG),
        ):
            analyzer_header = ui.label(analyzer.name).classes(TEXT_DIALOG_HEADER)
            status_label = (
                ui.label("Initializing...")
                .classes(TEXT_STATUS)
                .style(STYLE_STATUS_ACCENT)
            )

            step_list_container = ui.column().classes(COL_STACK_MT_4)

            log_container = ui.column().classes(COL_STACK_MT_2)

            with ui.row().classes(ROW_GAP_MT_4):
                cancel_btn = ui.button(
                    "Cancel Analysis",
                    icon="stop",
                    color="negative",
                    on_click=lambda: cancel_event.set(),
                ).props(gui_props.outline)
                cancel_btn.set_visibility(False)

                success_btn = ui.button(
                    "Continue",
                    icon="arrow_forward",
                    color="accent",
                    on_click=lambda: (
                        dialog.close(),
                        self.page.navigate_to(gui_routes.post_analysis),
                    ),
                ).style(STYLE_ACCENT_BUTTON)
                success_btn.set_visibility(False)

                close_btn = ui.button(
                    "Close",
                    color="cancel",
                    on_click=dialog.close,
                ).props(gui_props.outline)
                close_btn.set_visibility(False)

        analysis_complete = False
        step_rows: dict[str, tuple[ui.spinner, ui.icon, ui.label]] = {}
        current_step_name: str = None

        def _show_failure(message: str) -> None:
            """Show the first reported error and allow the dialog to be closed."""
            nonlocal analysis_complete
            if analysis_complete:
                return
            analysis_complete = True

            status_label.text = "Analysis failed"
            if current_step_name in step_rows:
                spinner, _, _ = step_rows[current_step_name]
                spinner.set_visibility(False)
            with log_container:
                ui.label(f"Error: {message}").classes(TEXT_ERROR_SM)
            cancel_btn.disable()
            close_btn.set_visibility(True)

        def _handle_message(msg: AnalysisQueueMessage) -> None:
            nonlocal analysis_complete, current_step_name

            if msg.type == "analyzer_start":
                analyzer_header.text = msg.analyzer_name or "Analyzer"
                status_label.text = "Analysis starting..."
                step_rows.clear()
                current_step_name = None

            elif msg.type == "analyzer_finish":
                pass

            elif msg.type == "step_start":
                step_name = msg.step_name or "Processing..."

                if current_step_name and current_step_name in step_rows:
                    _, _, prev_label = step_rows[current_step_name]
                    prev_label.classes(add=TEXT_MUTED, remove=TEXT_WEIGHT_MEDIUM)
                    prev_label.style(STYLE_CLEAR)

                current_step_name = step_name
                status_label.text = "Running analysis..."

                with step_list_container:
                    with ui.row().classes(ROW_INLINE):
                        spinner = ui.spinner("gears", size="sm")
                        checkmark = ui.icon("check_circle", color="primary", size="sm")
                        checkmark.set_visibility(False)
                        label = ui.label(step_name).classes(TEXT_WEIGHT_MEDIUM)
                step_rows[step_name] = (spinner, checkmark, label)

            elif msg.type == "step_finish":
                if current_step_name and current_step_name in step_rows:
                    spinner, checkmark, label = step_rows[current_step_name]
                    spinner.set_visibility(False)
                    checkmark.set_visibility(True)
                    label.classes(add=TEXT_MUTED, remove=TEXT_WEIGHT_MEDIUM)
                    label.style(STYLE_CLEAR)
                    label.text = current_step_name
                current_step_name = None

            elif msg.type == "step_progress":
                if current_step_name and current_step_name in step_rows:
                    _, _, label = step_rows[current_step_name]
                    progress_pct = (msg.step_progress or 0) * 100
                    label.text = f"{current_step_name} ({progress_pct:.0f}%)"

            elif msg.type == "log":
                with log_container:
                    label = ui.label(msg.message).classes(TEXT_SM)
                    if msg.progress is not None:
                        label.text = f"{msg.message} ({msg.progress * 100:.0f}%)"

            elif msg.type == "error":
                _show_failure(msg.message or "Unknown error")

            elif msg.type in ("complete", "cancelled"):
                analysis_complete = True
                status_label.set_visibility(False)
                if msg.type == "complete":
                    self.session.current_analysis = analysis.model
                    success_btn.set_visibility(True)
                    self.page.notify_success("Analysis completed!")
                else:
                    self.page.notify_warning("Analysis was canceled")
                cancel_btn.disable()

        def _poll_queue() -> bool:
            """Handle queued messages. Returns True if more may be waiting."""
            for _ in range(MAX_MESSAGES_PER_POLL):
                try:
                    msg_dict = queue.get_nowait()
                except Empty:
                    return False
                _handle_message(AnalysisQueueMessage(**msg_dict))
            return True

        async def run_analysis_task():
            try:
                result = await run.cpu_bound(
                    AnalysisContext.run_worker,
                    analysis.model,
                    analyzer.id,
                    input_columns_data,
                    secondary_analyzer_ids,
                    analysis.app_context.storage,
                    queue,
                    cancel_event,
                )
                analysis.model.is_draft = result.is_draft
            except Exception as e:
                self.page.notify_error("Analysis failed")
                print(f"Analysis error:\n{format_exc()}")
                # Prefer the worker's own error message, if it sent one. A worker
                # that died without reporting still has to end the run.
                while _poll_queue():
                    pass
                # str() of a SubprocessException includes the whole traceback.
                message = (
                    e.original_message
                    if isinstance(e, run.SubprocessException)
                    else str(e)
                )
                _show_failure(message or type(e).__name__)
            finally:
                if analysis.is_draft:
                    analysis.delete()

        dialog.open()
        timer = ui.timer(QUEUE_POLL_INTERVAL, _poll_queue)

        await run_analysis_task()

        while not analysis_complete:
            await sleep(QUEUE_POLL_INTERVAL)

        timer.cancel()
