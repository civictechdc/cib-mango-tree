# Figma map

Map from the Figma library to the NiceGUI app. The app does not load this file.

[CIB Mango Tree Library](https://www.figma.com/design/hmvnUfZnaWi5omFwBpdUWl/CIB-Mango-Tree-Library?node-id=695-992)

How the sync runs: [Figma sync](../docs/guides/contributing/figma-sync.md). Procedure: [Figma import](https://github.com/civictechdc/cib-mango-tree/wiki/Figma-import) wiki page.

Screens are the frames on the page **Updated Screens Only**. Color names are the variable names used on those frames. A Figma `/` or `-` is an `_` in Python. Each Figma color has its own `theme.py` field, even when two fields share a hex today. The name is the role. Existing field names stay as they are.

## Colors

Which Figma variable goes with which field in `src/cibmangotree/gui/theme.py`.

| Figma variable | theme.py field |
| --- | --- |
| `var(--q-primary)` | `brand_primary` |
| `var(--q-secondary)` | `brand_secondary` |
| `var(--q-accent)` | `brand_accent` |
| `var(--q-dark)` | `brand_dark` |
| `var(--q-positive)` | `status_positive` |
| `var(--q-negative)` | `status_negative` |
| `var(--q-info)` | `status_info` |
| `chart/color-1` | `chart_color_1` |
| `chart/color-2` | `chart_color_2` |
| `chart/color-3` | `chart_color_3` |
| `chart/color-4` | `chart_color_4` |
| `chart/color-5` | `chart_color_5` |
| `chart/color-6` | `chart_color_6` |
| `chart/color-7` | `chart_color_7` |
| `var(--chart-axis)` | `chart_axis` |
| `var(--color-text-default)` | `color_text_default` |
| `var(--color-text-heading)` | `color_text_heading` |
| `var(--text-secondary)` | `text_secondary` |
| `var(--color-text-on-dark)` | `color_text_on_dark` |
| `var(--color-surface-screen-fill)` | `color_surface_screen_fill` |
| `var(--color-surface-card)` | `color_surface_card` |
| `var(--color-surface-sidebar)` | `color_surface_sidebar` |
| `var(--color-off-white)` | `color_off_white` |
| `var(--color-white)` | `color_white` |
| `var(--color-outline-default)` | `color_outline_default` |
| `var(--outline-strong)` | `outline_strong` |
| `var(--outline-input)` | `outline_input` |
| `var(--color-gray-light)` | `color_gray_light` |
| `var(--color-surface-tint-2)` | `color_surface_tint_2` |
| `var(--color-surface-tint-4)` | `color_surface_tint_4` |
| `var(--color-tint-medium-blue)` | `color_tint_medium_blue` |
| `neutral/tan` | `neutral_tan` |
| `surface/footer` | `surface_footer` |
| `surface-neutral` | `surface_neutral` |

`brand_cancel`, `brand_progress`, `status_warning`, and the plot colors (`chart_highlight`, `chart_line`, `chart_border`, `chart_shadow`, and the tab10 palette) have no Figma variable yet.

Frame **01 Welcome** uses two fills that are not color variables: Delete button `#ebe7e0` (`color_button_muted`) and the selected project row `#d8e5f5` (`color_row_selected`). Frame **11a Manage Analyses** and the **05 Map Columns** table use `#fefefe` (`color_dialog_surface`).

## Screens

Which Figma frame goes with which Python file. Paths are under `src/cibmangotree/gui/`.

| Figma frame | Python file |
| --- | --- |
| 01 Welcome | `pages/start.py` |
| 01 Welcome · Logo option A · Mark beside the title | `pages/start.py` |
| 01 Welcome · Logo option B · Brand lockup, task heading | `pages/start.py` |
| 01 Welcome · Logo option C · Larger mark with title block | `pages/start.py` |
| 01a Create New Project (overlay) | `components/new_project_dialog.py` |
| 02 Choose a Dataset | `pages/importer.py` |
| 03 Data Preview | `pages/dataset_preview.py` |
| 03a Fix Import Settings (overlay) | `components/import_options.py` |
| 04 Select Test (header option) | `pages/analysis_workflow/analyzer_step.py` |
| 05 Map Columns | `pages/analysis_workflow/column_mapping_step.py` |
| 05 Map Columns · More labels (horizontal scroll) | `pages/analysis_workflow/column_mapping_step.py` |
| 06 Configure Parameters | `pages/analysis_workflow/params_step.py` |
| 07 Configure Summary | `pages/analysis_workflow/run_step.py` |
| 08 Phrases Dashboard | `dashboards/ngrams/dashboard.py` |
| 08 Phrases Dashboard · MacBook Pro 14 (1512 x 982) | `dashboards/ngrams/dashboard.py` |
| 08 Phrases Dashboard · 1440 wide · Single-panel sidebar | `dashboards/ngrams/dashboard.py` |
| 08 Phrases Dashboard · 1440 wide · Expanded to 1200 | `dashboards/ngrams/dashboard.py` |
| 09 Time Analysis Dashboard | `dashboards/time_coordination/dashboard.py` |
| 10 Open Project: What Next | `pages/analyzer_select.py` |
| 11 Review a Previous Analysis | `pages/analyzer_previous.py` |
| 11a Manage Analyses (overlay) | `components/manage_analyses.py` |
| 12 Analysis Options | `pages/analysis_post.py` |
| 13 Loading Dashboard | `dashboards/base_dashboard.py` |
