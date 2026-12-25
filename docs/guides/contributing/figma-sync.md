# Figma sync

!!! warning "Figma MCP server required"

    These tasks read the live Figma library only through the MCP server named
    **`figma`** (`https://mcp.figma.com/mcp`). Connect that server before you
    run them. Sign in as **cibmt_designer1** (`cibmangotree@gmail.com`), on the
    **Full** seat of the **CIB-MangoTree** Professional team. A View seat allows
    20 reads a month and will stop these tasks. If `figma` is not connected, stop.
    Do not guess hexes or other Figma values.

These tasks copy the Figma library into the NiceGUI app. Three Cursor skills do the work:

| Skill | What it updates |
| --- | --- |
| `figma-colors` | Color variables only: the **Colors** table in `ux/figma-map.md`, `GuiColors` in `theme.py`, and `test_theme.py`. |
| `figma-screens` | The shared chrome (page background, header, footer) in `base.py`, and every screen in the **Screens** table of `ux/figma-map.md`. |
| `figma-sync` | Picks the right skill for the request. When a request covers both, it runs `figma-colors` first, then `figma-screens`. |

The map is [`ux/figma-map.md`](https://github.com/civictechdc/cib-mango-tree/blob/main/ux/figma-map.md). The values the app imports are in `src/cibmangotree/gui/theme.py`. The app does not load `ux/figma-map.md`.

The maintainer procedure that these skills follow is on the [Figma import](https://github.com/civictechdc/cib-mango-tree/wiki/Figma-import) wiki page.

## Preparing the Figma frames

Each frame in the **Screens** table should contain only the elements that show the UI. The screen task reads everything inside a frame as part of the UI, so extra elements can produce a wrong screen update.

- Keep only the components, instances, and layers that show the screen layout.
- Remove design notes, callouts, arrows, redlines, specification text, sticky notes, comments, reference screenshots, and unused or hidden layers.

## What you need

- This repo open in Cursor.
- The MCP server named **`figma`** (`https://mcp.figma.com/mcp`) connected as **cibmt_designer1** (`cibmangotree@gmail.com`), on the **Full** seat of the **CIB-MangoTree** Professional team. See the warning at the top of this page. Without `figma`, these tasks cannot see the current library. A View seat allows 20 reads a month and will stop them.
- Access to the Figma file linked in `ux/figma-map.md`.
- The skill files on your machine:
    - `.cursor/skills/figma-sync/SKILL.md`
    - `.cursor/skills/figma-colors/SKILL.md`
    - `.cursor/skills/figma-screens/SKILL.md`

    Those files are gitignored. A fresh clone does not include them.

## Which task to run

In Agent mode, with `figma` connected, ask Cursor for the update you want. The `figma-sync` skill routes the request:

| You ask for | Skill that runs |
| --- | --- |
| Colors, hexes, the Colors table, or `GuiColors` | `figma-colors` only |
| The chrome, header, footer, page background, or one or more screens | `figma-screens` only |
| Both, or a Figma update that names neither | `figma-colors`, then `figma-screens` |

Example prompts:

- "Update theme colors from the Figma file."
- "Update the header and footer from Figma."
- "Update the 05 Map Columns screen from Figma."
- "Sync the GUI from the Figma library."

When you name only the shell, or only one frame, the screen task does that part. It does not walk the rest of the Screens table.

## Colors (`figma-colors`)

1. Read the color variables through `figma`, from the file linked in `ux/figma-map.md`.
2. Update the **Colors** table in that file.
3. Add or update the matching fields on `GuiColors` in `theme.py`, and the assertions in `src/cibmangotree/gui/tests/test_theme.py`.

Each Figma color gets its own `theme.py` field. The field name is the role. Two roles may share a hex today, and either hex can change later without the other.

A Figma `/` or `-` becomes `_` in Python. Drop a leading `var(--` and the closing `)`. Names that already exist in `theme.py` stay as they are. `var(--q-primary)` stays `brand_primary`.

Fields that `GuiPage._setup_colors()` registers (`brand_primary`, `brand_secondary`, and the other Quasar slots) change the running app when their hex changes. A new field does not change a screen until that screen uses the field.

The color task does not:

- Edit the **Screens** table, or change pages, components, or dashboards.
- Invent a Figma variable for `brand_cancel`, `brand_progress`, `status_warning`, `chart_highlight`, `chart_line`, `chart_border`, `chart_shadow`, or the tab10 palette. Those fields stay at their current hexes.
- Add `grey` or `red` to the Colors table. The toggle uses Quasar's own `"grey"` and `"red"` slot names.

## Screens (`figma-screens`)

The screen task does the shell first, then every row in the **Screens** table.

### Shell

1. Read the shared chrome through `figma`. Use the frames on the page **Updated Screens Only** and the Footer component those frames use.
2. Write the page background, header, and footer in `src/cibmangotree/gui/base.py`.
3. Put colors, type, spacing, and radius in `ux/figma-map.md`, then in `theme.py`. Use those constants in `base.py`.
4. Leave every file under `pages/`, `components/`, and `dashboards/` alone.

### Screens

1. Read each frame in the **Screens** table through `figma`.
2. Edit the Python file named in that row. Paths are under `src/cibmangotree/gui/`.
3. Put new colors, type, spacing, and radius in `ux/figma-map.md`, then in `theme.py`. Put the layout in that Python file.
4. Leave `base.py` alone in this pass. The shell pass owns it.

Several rows can name the same Python file. Logo options and extra dashboard sizes are the same file. The task reads each of those frames, then updates that file once.

### Rules for screen values

- The screen task does not replace `GuiColors` hexes. If a frame's color variable disagrees with `GuiColors`, it stops so the color task can update that variable.
- It adds layout, type, spacing, and radius constants to `theme.py`, and leaves constants the current frame does not change.
- `.classes()`, `.style()`, and `.props()` in GUI modules take named constants from `theme.py`. The `gui-styles` pre-commit hook rejects string literals. See [Styling](./styling.md).
- Quasar `color=` takes a slot name (`primary`, `secondary`, and the other names `GuiPage._setup_colors` registers).
- `CSS_ACCENT_BUTTON_LABEL` and the `ui.add_css` call in `base.py` stay. Filled accent and warning buttons, and warning toasts, use `color_text_default` inside `@layer theme`. `primary` and `secondary` keep light text.
- When a mapped hex changes, `test_theme.py` is updated too.

## Review before you commit

Review the diff before you commit.

After a color pass, check that:

- The Colors table has one row per Figma color variable.
- Every mapped `theme.py` hex matches Figma.
- `test_theme.py` asserts the same hexes.
- The no-Figma fields listed above are unchanged.
- No file under `src/cibmangotree/gui/pages/`, `components/`, or `dashboards/` changed.

After a screen pass, check that:

- A shell-only pass changed `base.py`, `theme.py`, and `ux/figma-map.md`, and nothing under `pages/`, `components/`, or `dashboards/`.
- A screen pass changed only the Python files named in the Screens rows it covered, plus `theme.py` and `ux/figma-map.md`. `base.py` is unchanged.
- `GuiColors` hexes are unchanged unless a color pass ran first.
- The `gui-styles` pre-commit hook passes.
- The changed screens look like their Figma frames when you run the app.

Then involve the UI team for review, refinement, and any needed UI updates.
