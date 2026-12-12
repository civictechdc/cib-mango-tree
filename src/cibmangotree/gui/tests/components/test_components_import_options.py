"""Behavior tests for gui.components.import_options.ImportOptionsDialog."""

from io import BytesIO

import pytest
from nicegui import ui
from nicegui.testing import User

from cibmangotree.gui.components.import_options import ImportOptionsDialog
from cibmangotree.importing.csv import CsvImportSession

pytestmark = pytest.mark.unit


async def test_import_options_dialog_builds_csv_controls(user: User) -> None:
    session = CsvImportSession(
        input_file=BytesIO(b"a,b\n1,2"),
        separator=",",
        quote_char='"',
    )

    @ui.page("/iod")
    def page() -> None:
        ImportOptionsDialog(
            import_session=session,
            selected_file=BytesIO(b"a,b\n1,2"),
            on_retry=lambda _s: None,
        )

    await user.open("/iod")
    await user.should_see("Fix Import Settings")
    await user.should_see("Column separator:")
