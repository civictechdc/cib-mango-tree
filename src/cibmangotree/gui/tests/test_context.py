"""Behavior tests for gui.context.GUIContext."""

from unittest.mock import MagicMock

import pytest

from cibmangotree.app import App
from cibmangotree.gui.context import GUIContext

pytestmark = pytest.mark.unit


def test_gui_context_holds_app_reference() -> None:
    app = MagicMock(spec=App)
    ctx = GUIContext(app=app)
    assert ctx.app is app
