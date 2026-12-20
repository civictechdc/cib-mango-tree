"""Start-page interactions, driven by the User fixture.

Create, cancel, and the disabled open/delete buttons are Python click handlers.
"""

from pathlib import Path

from nicegui import ui
from nicegui.testing import User
from nicegui.testing.user_interaction import UserInteraction

from cibmangotree.app import App
from cibmangotree.gui.tests.e2e.helpers import click_button, open_app, seed_project


async def test_start_page_shows_project_actions(user: User, ui_app: App) -> None:
    open_app(ui_app)

    await user.open("/")

    await user.should_see("Create New")
    await user.should_see("Your Projects")
    await user.should_see("Delete")
    assert ui_app.context.storage._data_dir is not None
    assert Path(ui_app.context.storage.user_data_dir).is_dir()


async def test_create_project_requires_a_name(user: User, ui_app: App) -> None:
    open_app(ui_app)
    await user.open("/")

    user.find("Create New").click()
    await user.should_see("Project Name")
    user.find("Next").click()

    await user.should_see("Please enter a project name")
    assert ui_app.list_projects() == []


async def test_create_project_cancel_stays_on_start(user: User, ui_app: App) -> None:
    session = open_app(ui_app)
    await user.open("/")

    user.find("Create New").click()
    await user.should_see("Create New Project", retries=20)
    click_button(user, "Cancel")

    await user.should_see("Your Projects")
    assert session.new_project_name is None


async def test_create_project_continues_to_import(user: User, ui_app: App) -> None:
    session = open_app(ui_app)
    await user.open("/")

    user.find("Create New").click()
    await user.should_see("Create New Project", retries=20)
    user.find(kind=ui.input).type("Baseline Project")
    click_button(user, "Next")

    await user.should_see("Choose a Dataset File", retries=20)
    assert session.new_project_name == "Baseline Project"


async def test_open_and_delete_do_nothing_without_a_selection(
    user: User, ui_app: App
) -> None:
    project = seed_project(ui_app, "Kept project")
    open_app(ui_app)
    await user.open("/")

    table = next(iter(user.find(kind=ui.table).elements))
    assert any(row["project_name"] == "Kept project" for row in table.rows)
    click_button(user, "Delete")

    await user.should_see("Your Projects")
    assert [item.display_name for item in ui_app.list_projects()] == [
        project.display_name
    ]


async def test_delete_multiple_selected_projects(user: User, ui_app: App) -> None:
    seed_project(ui_app, "First project")
    seed_project(ui_app, "Second project")
    kept = seed_project(ui_app, "Kept project")
    open_app(ui_app)
    await user.open("/")

    table = next(iter(user.find(kind=ui.table).elements))
    table.selected = [
        row for row in table.rows if row["project_name"] != kept.display_name
    ]
    click_button(user, "Delete")

    await user.should_see("Delete 2 projects?", retries=20)
    confirm_button = max(
        (btn for btn in user.find(kind=ui.button).elements if btn.text == "Delete"),
        key=lambda btn: btn.id,
    )
    UserInteraction(user, {confirm_button}, None).click()

    await user.should_see("Deleted 2 projects", retries=20)
    assert [item.display_name for item in ui_app.list_projects()] == [kept.display_name]
