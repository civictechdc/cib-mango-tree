# Figma color sync

!!! warning "Figma MCP server required"

    This task reads live color variables only through the MCP server named
    **`figma`** (`https://mcp.figma.com/mcp`). Connect that server before you
    run this. Sign in as **cibmt_designer1** (`cibmangotree@gmail.com`), on the
    **Full** seat of the **CIB-MangoTree** Professional team. A View seat allows
    20 reads a month and will stop this task. If `figma` is not connected, stop.
    Do not guess hexes.

This task copies color roles from the Figma library into the app's theme. It does not restyle screens.

The map is [`ux/figma-map.md`](../../../ux/figma-map.md). The values the app imports are in `src/cibmangotree/gui/theme.py`. The app does not load `ux/figma-map.md`.

## What the task does

1. Read the color variables through the MCP server named **`figma`** (`https://mcp.figma.com/mcp`), from the file linked in `ux/figma-map.md`.
2. Update the **Colors** table in that file.
3. Add or update the matching fields on `GuiColors` in `theme.py`, and the assertions in `src/cibmangotree/gui/tests/test_theme.py`.

Each Figma color gets its own `theme.py` field. The field name is the role. Two roles may share a hex today, and either hex can change later without the other.

A Figma `/` or `-` becomes `_` in Python. Drop a leading `var(--` and the closing `)`. Names that already exist in `theme.py` stay as they are. `var(--q-primary)` stays `brand_primary`.

## What it does not do

- It does not edit the **Screens** table, and it does not change pages, components, or dashboards.
- It does not invent a Figma variable for `brand_cancel`, `brand_progress`, `status_warning`, `chart_highlight`, `chart_line`, `chart_border`, `chart_shadow`, or the tab10 palette. Those fields stay at their current hexes.
- It does not add `grey` or `red` to the Colors table. The toggle uses Quasar's own `"grey"` and `"red"` slot names.

Fields that `GuiPage._setup_colors()` registers (`brand_primary`, `brand_secondary`, and the other Quasar slots) change the running app when their hex changes. A new field does not change a screen until that screen uses the field. Using the new fields on screens is a separate task.

## What you need

- This repo open in Cursor.
- The MCP server named **`figma`** (`https://mcp.figma.com/mcp`) connected as **cibmt_designer1** (`cibmangotree@gmail.com`), on the **Full** seat of the **CIB-MangoTree** Professional team. See the warning at the top of this page. Without `figma`, this task cannot see the current hexes. A View seat allows 20 reads a month and will stop this task.
- Access to the Figma file linked in `ux/figma-map.md`.
- The skill file `.cursor/skills/figma-colors/SKILL.md` on your machine. That file is gitignored. A fresh clone does not include it.

## How to run it

In Agent mode, with the MCP server named **`figma`** (`https://mcp.figma.com/mcp`) connected, ask Cursor to update the theme colors from Figma. For example: "Update theme colors from the Figma file."

The skill tells the agent to follow the rules above. Review the diff before you commit.

Check that:

- The Colors table has one row per Figma color variable.
- Every mapped `theme.py` hex matches Figma.
- `test_theme.py` asserts the same hexes.
- The no-Figma fields listed above are unchanged.
- No file under `src/cibmangotree/gui/pages/`, `components/`, or `dashboards/` changed.
