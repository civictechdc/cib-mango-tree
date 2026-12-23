"""GUI style constants for NiceGUI: brand colors, Quasar roles/props, Tailwind classes, CSS.

Values follow the Figma library mapped in ``ux/figma-map.md``. The figma-colors skill updates ``GuiColors`` hexes only. Every other constant in this file is written by hand.
This module is what GUI code imports. It does not load that file.

IMPORT CONSTANTS FROM HERE; DO NOT HARD-CODE STYLE STRINGS IN GUI MODULES.

See docs/guides/contributing/styling.md.
"""

from pydantic import BaseModel, ConfigDict, Field


class GuiColors(BaseModel):
    """Brand, status, and chart colors.

    Hex values match the Figma library mapped in ``ux/figma-map.md``.
    ``GuiPage._setup_colors`` maps these hexes onto Quasar named slots via
    ``ui.colors(...)``.

    Quasar widgets take slot names on ``color=`` (e.g. ``"primary"``);
    charts/CSS use ``gui_colors.*`` hexes directly.
    """

    model_config = ConfigDict(frozen=True)

    brand_primary: str = Field(default="#4e823b", description="Brand primary")
    brand_secondary: str = Field(default="#2a4a23", description="Brand secondary")
    brand_accent: str = Field(default="#f7ba2d", description="Brand accent")
    brand_dark: str = Field(default="#2a4a23", description="Brand dark")
    brand_cancel: str = Field(default="#424242", description="Brand cancel")
    brand_progress: str = Field(default="#f3921e", description="Brand progress")
    status_positive: str = Field(default="#4e823b", description="Status positive")
    status_negative: str = Field(default="#bc3a11", description="Status negative")
    status_warning: str = Field(default="#f7ba2d", description="Status warning")
    status_info: str = Field(default="#aac3ec", description="Status info")
    grey: str = Field(
        default="#9e9e9e", description="Toggle inactive (group mode); Quasar $grey"
    )
    red: str = Field(
        default="#f44336", description="Toggle inactive (standalone mode); Quasar $red"
    )
    chart_color_1: str = Field(default="#4e823b", description="Chart color 1")
    chart_color_2: str = Field(default="#325caa", description="Chart color 2")
    chart_color_3: str = Field(default="#ca6c38", description="Chart color 3")
    chart_color_4: str = Field(default="#d42483", description="Chart color 4")
    chart_color_5: str = Field(default="#829a35", description="Chart color 5")
    chart_color_6: str = Field(default="#9c917c", description="Chart color 6")
    chart_color_7: str = Field(default="#2a4a23", description="Chart color 7")
    chart_axis: str = Field(default="#666157", description="Chart axis")
    color_text_default: str = Field(default="#272521", description="Text default")
    color_text_heading: str = Field(default="#2a4a23", description="Text heading")
    text_secondary: str = Field(default="#666157", description="Text secondary")
    color_text_on_dark: str = Field(default="#ffffff", description="Text on dark")
    color_surface_screen_fill: str = Field(
        default="#fffbf5", description="Surface screen fill"
    )
    color_surface_card: str = Field(default="#ffffff", description="Surface card")
    color_surface_sidebar: str = Field(default="#f5f7fc", description="Surface sidebar")
    color_off_white: str = Field(default="#fffbf5", description="Off white")
    color_white: str = Field(default="#ffffff", description="White")
    color_outline_default: str = Field(default="#d9d2c3", description="Outline default")
    outline_strong: str = Field(default="#bdb6a8", description="Outline strong")
    outline_input: str = Field(default="#666157", description="Outline input")
    color_gray_light: str = Field(default="#f4f0e7", description="Gray light")
    color_surface_tint_2: str = Field(default="#d4dff3", description="Surface tint 2")
    color_surface_tint_4: str = Field(default="#f2f4c9", description="Surface tint 4")
    color_tint_medium_blue: str = Field(
        default="#aac3ec", description="Tint medium blue"
    )
    neutral_tan: str = Field(default="#d9d2c3", description="Neutral tan")
    surface_footer: str = Field(default="#4e823b", description="Surface footer")
    surface_neutral: str = Field(
        default="#efedeb", description="Map Columns table header"
    )
    color_dialog_surface: str = Field(
        default="#fefefe",
        description="Manage Analyses card and Map Columns table fill",
    )
    color_button_muted: str = Field(
        default="#ebe7e0",
        description="Welcome Delete button fill on 01 Welcome",
    )
    color_row_selected: str = Field(
        default="#d8e5f5",
        description="Selected project row on 01 Welcome",
    )
    chart_highlight: str = Field(default="#d62728", description="Chart highlight")
    chart_line: str = Field(default="black", description="Chart line")
    chart_border: str = Field(default="white", description="Chart border")
    chart_shadow: str = Field(default="rgba(0, 0, 0, 0.3)", description="Chart shadow")
    tab_10_palette_0: str = Field(default="#1f77b4", description="Tab10 palette 0")
    tab_10_palette_1: str = Field(default="#ff7f0e", description="Tab10 palette 1")
    tab_10_palette_2: str = Field(default="#2ca02c", description="Tab10 palette 2")
    tab_10_palette_3: str = Field(
        default="#d62728", description="Tab10 palette 3 (same as chart_highlight)"
    )
    tab_10_palette_4: str = Field(default="#9467bd", description="Tab10 palette 4")
    tab_10_palette_5: str = Field(default="#8c564b", description="Tab10 palette 5")
    tab_10_palette_6: str = Field(default="#e377c2", description="Tab10 palette 6")
    tab_10_palette_7: str = Field(default="#7f7f7f", description="Tab10 palette 7")
    tab_10_palette_8: str = Field(default="#bcbd22", description="Tab10 palette 8")
    tab_10_palette_9: str = Field(default="#17becf", description="Tab10 palette 9")

    @property
    def tab_10_palette(self) -> tuple[str, ...]:
        """Indexed Tableau/matplotlib tab10 series colors for ngrams plots."""
        return (
            self.tab_10_palette_0,
            self.tab_10_palette_1,
            self.tab_10_palette_2,
            self.tab_10_palette_3,
            self.tab_10_palette_4,
            self.tab_10_palette_5,
            self.tab_10_palette_6,
            self.tab_10_palette_7,
            self.tab_10_palette_8,
            self.tab_10_palette_9,
        )


class GuiURLS(BaseModel):
    """External links rendered in the page footer (base.py)."""

    model_config = ConfigDict(frozen=True)

    github_url: str = Field(
        default="https://github.com/civictechdc/cib-mango-tree",
        description="GitHub repository URL",
    )
    instagram_url: str = Field(
        default="https://www.instagram.com/cibmangotree",
        description="Instagram profile URL",
    )
    website_url: str = Field(
        default="https://cibmangotree.org", description="Official website URL"
    )


class GuiProps(BaseModel):
    """Quasar / NiceGUI .props(...) presentation flags."""

    model_config = ConfigDict(frozen=True)

    flat: str = Field(
        default="flat",
        description="Header/back/exit dialogs; stepper Back; ngrams cancel",
    )
    outline: str = Field(
        default="outline",
        description="Cancel/close buttons in dialogs and export/import",
    )
    unelevated: str = Field(
        default="unelevated", description="Time-coordination dashboard chrome"
    )
    footer_icon: str = Field(
        default="unelevated",
        description="Footer home and back icon buttons",
    )
    no_caps: str = Field(
        default="no-caps", description="Dataset preview action buttons"
    )
    segmented: str = Field(
        default="no-caps unelevated color=info",
        description="Fix Import Settings segmented options",
    )
    analyzer_title: str = Field(
        default="flat no-caps align=left",
        description="Select Test card title button",
    )
    dense: str = Field(default="dense", description="Time-coordination controls")
    flat_round_dense: str = Field(
        default="flat round dense aria-label='Close'",
        description="Ngrams dialog close icon button",
    )
    slider_vertical: str = Field(
        default="vertical reverse", description="Time coordination zoom slider"
    )
    carousel_prev: str = Field(
        default="flat round dense aria-label='Previous tests'",
        description="Select Test carousel previous arrow button",
    )
    carousel_next: str = Field(
        default="flat round dense aria-label='Next tests'",
        description="Select Test carousel next arrow button",
    )
    outline_dense: str = Field(
        default="outline dense", description="Ngrams secondary actions"
    )
    disable: str = Field(
        default="disable", description="Start page Open/Delete until a row is selected"
    )
    loading: str = Field(
        default="loading", description="Show spinner on buttons while an action runs"
    )
    autofocus: str = Field(default="autofocus", description="New Project name input")
    persistent: str = Field(
        default="persistent", description="Analysis run progress dialog"
    )
    use_chips: str = Field(
        default="use-chips", description="Column mapping step selects"
    )
    map_select: str = Field(
        default="outlined dense", description="Map Columns column menus"
    )
    phrase_select: str = Field(
        default="outlined dense", description="Phrase length min and max menus"
    )
    phrase_search: str = Field(
        default="outlined dense",
        description="Phrases dashboard keyword filter",
    )
    instant_feedback: str = Field(
        default="instant-feedback", description="Export progress bar"
    )
    stepper: str = Field(
        default="horizontal animated", description="Analysis config and run stepper"
    )
    clearable_off: str = Field(
        default='clearable autocomplete="off"', description="Ngrams search input"
    )
    tooltip_offset: str = Field(
        default='anchor="bottom middle" self="top middle" :offset="[210, 8]"',
        description="Import options info tooltips",
    )
    table_sticky: str = Field(
        default="flat bordered separator='horizontal' sticky-header",
        description="Start page projects table",
    )


class GuiConstants(BaseModel):
    """Container for colors, urls, and props."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    colors: GuiColors = Field(...)
    urls: GuiURLS = Field(...)
    props: GuiProps = Field(...)


# Singletons — used by base.py / GUI modules; gui_constants for tests.
gui_colors = GuiColors()
gui_urls = GuiURLS()
gui_props = GuiProps()
gui_constants = GuiConstants(colors=gui_colors, urls=gui_urls, props=gui_props)

# ---------------------------------------------------------------------------
# Tailwind / Quasar class strings — NiceGUI .classes(...)
# Grouped by layout role. Prefer composing related CARD_/ROW_/COL_ values.
# ---------------------------------------------------------------------------

SPACING_MB_4 = "mb-4"
SPACING_MB_6 = "mb-6"

ITEMS_CENTER = "items-center"
JUSTIFY_CENTER = "justify-center"
ROW_CENTERED = f"w-full {ITEMS_CENTER}"
ROW_END = f"w-full {ITEMS_CENTER} justify-end gap-4"
WIDTH_FULL = "w-full"

# Cards — analysis workflow, dialogs, progress UI
CARD_FLAT = "shadow-none border border-gray-200"
CARD_EXPLORE_CHART = (
    f"{WIDTH_FULL} relative {CARD_FLAT}"  # time-coordination network outline
)
CARD_CONTENT = f"w-full p-4 {CARD_FLAT}"  # run_step summary
CARD_PARAM = f"w-72 p-4 {CARD_FLAT}"  # analysis.py param cards
CARD_MAPPING = f"p-4 {CARD_FLAT}"  # column_mapping_step cards
CARD_DIALOG_FULL = "w-full"  # export / manage-analyses dialogs
CARD_DIALOG_PADDED = "w-full p-3"  # import_options dialog
CARD_DIALOG_MD = "w-96"  # new_project_dialog
CARD_DIALOG_NARROW = f"w-80 {ITEMS_CENTER}"  # exit_confirmation
CARD_PROGRESS = f"{ITEMS_CENTER} {JUSTIFY_CENTER} gap-6"  # run_step progress dialog

# Rows — shared action/toolbars and form rows (components + workflow steps)
ROW_CENTERED_GAP = f"{ITEMS_CENTER} gap-1"
ROW_LAYOUT = f"{ROW_CENTERED} gap-2 mb-2"  # import_options labeled rows
ROW_ACTIONS = "w-full justify-end gap-2"  # dialog footers
ROW_ACTIONS_MT_3 = f"{ROW_ACTIONS} mt-3"
ROW_ACTIONS_MT_4 = f"{ROW_ACTIONS} mt-4"
ROW_WRAP_CENTER = f"flex-wrap gap-6 {JUSTIFY_CENTER} w-full"  # param/column card grids
ROW_GAP_2 = "gap-2"
ROW_GAP_MT = f"{ROW_GAP_2} mt-2 w-full"  # analysis time-binning controls
ROW_GAP_MT_4 = "gap-4 mt-4"  # run_step dialog actions
ROW_INLINE = f"{ITEMS_CENTER} gap-2"  # export/run status rows
ROW_STATUS = f"{ROW_INLINE} {SPACING_MB_4}"  # export complete header
ROW_TOOLBAR_END = "w-full gap-4 mt-4 justify-end"  # start page Open/Delete

# Columns — stacks and step bodies
COL_STACK = "w-full gap-1"
COL_STACK_MB_4 = f"{COL_STACK} {SPACING_MB_4}"  # export checkbox/status stacks
COL_STACK_MT_2 = f"{COL_STACK} mt-2"  # run_step log list
COL_STACK_MT_4 = f"{COL_STACK} mt-4"  # run_step step list
COL_STEP_BODY = f"w-full {ITEMS_CENTER} gap-6"  # column/params/run step shells
COL_GAP_2 = "gap-2"
COL_FULL = "w-full"

# Widths / sizes — inputs, grids, start-page chrome
WIDTH_FULL_MT_2 = f"{WIDTH_FULL} mt-2"
WIDTH_FULL_MB_4 = f"{WIDTH_FULL} {SPACING_MB_4}"
WIDTH_FULL_H_64 = f"{WIDTH_FULL} h-64"  # preview/previous/dataset grids
PREVIEW_GRID_TABLE = f"{WIDTH_FULL_H_64} preview-grid"
WIDTH_TOOLTIP = "w-64"
WIDTH_UNIT_SELECT = "w-32"  # analysis time-binning unit
WIDTH_AMOUNT = "w-24"  # analysis time-binning amount
WIDTH_SKIP_ROWS = "w-48"  # import_options skip-rows input
SIZE_LOGO = f"size-24 {SPACING_MB_4}"  # start page hero logo
COL_WELCOME = "w-full items-start gap-2"
COL_WELCOME_COPY = "items-start"
ROW_WELCOME_HEAD = "w-full items-center justify-between"
ROW_WELCOME_ACTIONS = "items-center gap-2"
STYLE_WELCOME_LOGO_ROW = "width: 100%; height: 56px; align-items: flex-start;"
STYLE_LOGO_MARK = "width: 44px; height: 37px; display: block;"
STYLE_BRAND_LOCKUP = (
    "width: 100%; align-items: center; gap: 7px; height: 56px; padding-left: 29px;"
)
STYLE_LOGO_LOCKUP = "width: 38px; height: 32px; display: block;"
STYLE_BRAND_NAME = (
    f"font-size: 16px; font-weight: 600; line-height: 24px; "
    f"color: {gui_colors.color_text_heading};"
)
STYLE_WELCOME_PAGE = (
    "height: auto; width: 100%; max-width: 1020px; margin: 0 auto; "
    "padding: 24px 30px 0;"
)
STYLE_WELCOME_TITLE = (
    f"font-size: 22px; font-weight: 600; line-height: 28px; "
    f"color: {gui_colors.color_text_heading};"
)
STYLE_WELCOME_SUB = (
    f"font-size: 14px; font-weight: 500; line-height: 24px; "
    f"color: {gui_colors.text_secondary};"
)
STYLE_WELCOME_DELETE = (
    f"background-color: {gui_colors.color_button_muted}; "
    f"color: {gui_colors.color_text_default}; "
    "height: 32px; min-height: 32px; padding: 0 12px; border-radius: 4px; "
    "font-size: 14px; font-weight: 500; line-height: 20px;"
)
STYLE_WELCOME_CREATE = (
    f"height: 32px; min-height: 32px; padding: 0 12px; border-radius: 4px; "
    f"color: {gui_colors.color_text_default}; "
    "font-size: 14px; font-weight: 500; line-height: 20px;"
)
TABLE_PROJECTS = (
    "w-full my-sticky-table"  # start page; pairs with HEAD_HTML_STICKY_TABLE
)

# Typography / muted / error text — workflow steps, dialogs, forms
TEXT_HEADING = "text-h6"
TEXT_MUTED = "text-grey-8"
TEXT_BASE = "text-base"
TEXT_BODY2 = "text-body2"
TEXT_SM = "text-sm"
TEXT_BOLD = "font-bold"
TEXT_WEIGHT_MEDIUM = "font-medium"
TEXT_NEGATIVE = "text-negative"
TEXT_SECTION_HEADING = f"{TEXT_HEADING} {SPACING_MB_4}"
TEXT_HEADING_MUTED = f"{TEXT_HEADING} {TEXT_MUTED}"  # start "Projects"
TEXT_DIALOG_TITLE = f"{TEXT_HEADING} mb-2"  # import_options
TEXT_DIALOG_LEAD = "w-full break-words text-lg mb-2"
TEXT_DIALOG_HEADER = "text-xl font-semibold"  # run_step analyzer name
TEXT_TOOLTIP_BODY = f"{TEXT_BASE} leading-relaxed whitespace-normal"
TEXT_FIELD_LABEL = f"{TEXT_BASE} {TEXT_BOLD}"
TEXT_MUTED_MB_4 = f"{TEXT_MUTED} {SPACING_MB_4}"
TEXT_MUTED_SM = f"{TEXT_SM} {TEXT_MUTED}"
TEXT_STEP_TITLE = f"text-lg {TEXT_BOLD} {SPACING_MB_4}"  # workflow step titles
TEXT_SUBTITLE_BOLD_MT = f"text-subtitle2 {TEXT_BOLD} mt-2"  # export sections
TEXT_CENTER_MB_4 = f"text-center {SPACING_MB_4}"  # exit_confirmation message
TEXT_STATUS = f"{TEXT_BASE} {TEXT_WEIGHT_MEDIUM}"  # run_step status line
TEXT_BASE_MB_4 = f"{TEXT_BASE} {SPACING_MB_4}"
TEXT_HINT_SM = f"{SPACING_MB_4} {TEXT_SM}"
TEXT_MUTED_SM_MB_2 = f"{TEXT_SM} {TEXT_MUTED} mb-2"
TEXT_MUTED_SM_MT_2 = f"{TEXT_SM} {TEXT_MUTED} mt-2"
TEXT_NEGATIVE_MB_6 = f"{TEXT_NEGATIVE} {SPACING_MB_6}"  # delete confirmations
TEXT_SM_NEGATIVE = f"{TEXT_SM} {TEXT_NEGATIVE}"
TEXT_ERROR_SM = f"{TEXT_NEGATIVE} {TEXT_BOLD} {TEXT_SM}"  # run_step errors

ICON_INFO = "text-grey-7 cursor-pointer"  # param/import/column info icons

# ---------------------------------------------------------------------------
# Page- and dashboard-level class layouts (base header/footer, dashboards,
# analyzer select, choice forks). More specific than the shared ROW_/COL_ set.
# ---------------------------------------------------------------------------
FLEX_CENTER = f"flex {ITEMS_CENTER}"  # base.py header/footer clusters
FLEX_CENTER_GAP_2 = f"{FLEX_CENTER} {ROW_GAP_2}"
FLEX_CENTER_GAP_3 = f"{FLEX_CENTER} gap-3"
ROW_HEADER = f"{WIDTH_FULL} {ITEMS_CENTER} justify-between"  # base.py header
ROW_HEADER_TITLE = f"{WIDTH_FULL} {ITEMS_CENTER} {JUSTIFY_CENTER}"
ROW_GAP_4 = "gap-4"  # choice_fork / analysis_post / analyzer_previous
ROW_FOOTER_START = f"{FLEX_CENTER} {ROW_GAP_4} flex-1"
ROW_FOOTER_END = f"{FLEX_CENTER} {ROW_GAP_4} flex-1 justify-end"
ROW_GAP_4_END = f"{ROW_GAP_4} justify-end"  # ngrams confirm dialog
ROW_FULL_CENTER = f"{WIDTH_FULL} {JUSTIFY_CENTER}"  # hashtags/ngrams dashboard shells
ROW_FULL_GAP_4 = f"{WIDTH_FULL} {ROW_GAP_4}"
ROW_FULL_ITEMS_GAP_4 = f"{WIDTH_FULL} {ITEMS_CENTER} {ROW_GAP_4}"
ROW_SPACED = f"{WIDTH_FULL} justify-between {ITEMS_CENTER}"
ROW_CENTER_GAP_4_FULL = (
    f"{ITEMS_CENTER} {JUSTIFY_CENTER} {ROW_GAP_4} {WIDTH_FULL}"  # analyzer_step
)
ROW_EXPLORE = f"{WIDTH_FULL} items-stretch {ROW_GAP_4} flex-wrap"  # time-coordination
ROW_LEGEND = f"{ITEMS_CENTER} {ROW_GAP_4} mb-2 flex-wrap {JUSTIFY_CENTER}"
ROW_LOADING = f"{WIDTH_FULL} {ITEMS_CENTER} {JUSTIFY_CENTER} gap-3 mt-4"  # compare_page
ROW_META_MUTED = f"{TEXT_BODY2} {TEXT_MUTED} gap-7"  # ngrams meta row
ROW_EXPLORE_TOOL_TOGGLE = (
    f"{ROW_CENTERED_GAP} no-wrap"  # info icon + Magnify/Grab toggle
)
COL_CENTERED_FULL = f"{ITEMS_CENTER} {WIDTH_FULL}"
COL_CONTENT_CENTER = (
    f"{ITEMS_CENTER} {JUSTIFY_CENTER} gap-8"  # GuiPage.centered_content
)
COL_CONTENT_START = f"{ITEMS_CENTER} justify-start gap-8"
COL_FULL_GAP_2 = f"{WIDTH_FULL} {ROW_GAP_2}"
COL_GAP_3 = "gap-3"
COL_LOADING = f"{WIDTH_FULL} {ITEMS_CENTER} {JUSTIFY_CENTER}"  # base_dashboard loading
COL_PLACEHOLDER = f"{ITEMS_CENTER} {JUSTIFY_CENTER}"
COL_DASHBOARD = f"w-3/4 p-4 {ROW_GAP_4}"  # hashtags/ngrams main column
COL_EXPLORE_CHART_TOOLS = (
    f"absolute top-2 right-2 z-10 {ITEMS_CENTER} gap-1"  # zoom/tool overlpay
)
HEIGHT_EXPLORE_ZOOM_SLIDER = "h-40"  # Time cord height
BLOCK_PT_12 = f"pt-12 {WIDTH_FULL} {ITEMS_CENTER}"  # analysis_config_and_run
BLOCK_PT_6 = f"pt-6 {WIDTH_FULL} {ITEMS_CENTER}"
BLOCK_PT_12_CENTER = f"pt-12 flex {JUSTIFY_CENTER} {WIDTH_FULL}"  # analyzer_step
BLOCK_ANALYZER_GRID = "w-[64rem] max-w-full"
CARD_ANALYZER_DESC = "w-[40rem] shadow-none"
CARD_FLEX_1 = "flex-1"  # hashtags side panels
INVISIBLE = "invisible"  # hides but keeps layout space; hashtags users panel
SCROLL_MAX_H_72 = "max-h-72"  # analyzer_step description
SCROLL_PAIR = f"{WIDTH_FULL} mt-4"  # time-coordination compare posts
STYLE_SCROLL_PAIR = "height: calc(100vh - 240px); min-height: 384px;"
WIDTH_QUARTER = "w-1/4"  # ngrams sidebar
WIDTH_FULL_WRAP = f"{WIDTH_FULL} break-words"
LINK_BRAND = f"inline-flex {ITEMS_CENTER} no-underline"  # base footer
LINK_ICON = (
    f"inline-flex {ITEMS_CENTER} {JUSTIFY_CENTER} text-white no-underline size-5"
)
LOGO_BADGE = "bg-white rounded-full p-1.5"
SIZE_ICON_SM = "size-5"
SVG_FILL_FULL = "size-full fill-current"

# Dashboard / page secondary typography (beyond the shared TEXT_* set above)
TEXT_LG = "text-lg"
TEXT_H5 = "text-h5"  # time-coordination titles
TEXT_FOOTER = f"{TEXT_SM} {TEXT_BOLD}"  # base.py footer labels
TEXT_BODY_MUTED = f"{TEXT_BODY2} {TEXT_MUTED}"
TEXT_BODY_MUTED_MB_2 = f"{TEXT_BODY2} {TEXT_MUTED} mb-2"
TEXT_BODY_NEGATIVE = f"{TEXT_BODY2} {TEXT_NEGATIVE}"
TEXT_CAPTION_MUTED = f"text-caption {TEXT_MUTED}"
TEXT_MUTED_MT_4 = f"{TEXT_MUTED} mt-4"
TEXT_NEGATIVE_MT_4 = "text-negative mt-4"
TEXT_PLACEHOLDER_TITLE = f"{TEXT_HEADING} {TEXT_MUTED} mt-4"
ICON_MUTED = "text-grey-5"  # placeholder dashboard

# ---------------------------------------------------------------------------
# Inline CSS — NiceGUI .style(...)
# ---------------------------------------------------------------------------
STYLE_CENTERED = "max-width: 960px; margin: 0 auto;"  # workflow steps + start
STYLE_LABEL_MIN_WIDTH = "min-width: 160px"  # import_options labels
STYLE_CARD_FLEX_MIN = "flex: 1 1 0; min-width: 160px"  # column_mapping cards
STYLE_EXPLORE_CHART = "display:block; width:100%; min-width:100%; height:520px;"
STYLE_IMPORT_DIALOG = "min-width: 600px; max-width: 800px"
STYLE_EXPORT_DIALOG = "min-width: 500px; max-width: 700px"
STYLE_PROGRESS_DIALOG = "width: 600px; max-width: 90vw; padding: 2rem;"  # run_step
STYLE_CHART_HEIGHT = "height: 320px"  # params_step window preview
STYLE_STATUS_ACCENT = f"color: {gui_colors.brand_progress}"  # run_step status text
STYLE_PROMPT = "font-size: 1.05rem"  # choice_fork / analysis_post prompts
STYLE_FORK_PROMPT = (
    f"font-size: 20px; font-weight: 600; line-height: 28px; text-align: center; "
    f"color: {gui_colors.color_text_default};"
)
STYLE_STEP_TITLE = (
    f"font-size: 16px; font-weight: 600; line-height: 24px; text-align: center; "
    f"color: {gui_colors.color_text_default};"
)
STYLE_DIALOG_TITLE = (
    f"font-size: 16px; font-weight: 600; line-height: 24px; "
    f"color: {gui_colors.color_text_default};"
)
STYLE_PREVIEW_BODY = (
    f"font-size: 12px; font-weight: 400; line-height: 18px; "
    f"color: {gui_colors.text_secondary};"
)
STYLE_DIALOG_LABEL = (
    f"font-size: 14px; font-weight: 500; line-height: 24px; "
    f"color: {gui_colors.color_text_heading};"
)
STYLE_TEXT_BUTTON = (
    f"color: {gui_colors.color_text_heading}; background: transparent; "
    "height: 32px; min-height: 32px; padding: 0 12px; box-shadow: none;"
)
STYLE_ACCENT_BUTTON = (
    f"height: 32px; min-height: 32px; padding: 0 12px; border-radius: 4px; "
    f"color: {gui_colors.color_text_default};"
)
STYLE_STEP_NAV = (
    "gap: 16px; justify-content: flex-end; width: 100%; " "padding: 0 16px 16px;"
)
COL_ANALYZER_COPY = "flex-1 gap-1"
STYLE_ANALYZER_CAROUSEL = "display: flex; align-items: center; gap: 12px; width: 100%;"
STYLE_CAROUSEL_ARROW = (
    f"flex: 0 0 auto; height: 120px; color: {gui_colors.brand_primary};"
)
STYLE_ANALYZER_ROW = (
    "display: flex; flex: 1; min-width: 0; gap: 24px; align-items: stretch; "
    "flex-wrap: nowrap; overflow-x: auto; scroll-snap-type: x mandatory; "
    "scroll-behavior: smooth; padding-bottom: 8px;"
)
STYLE_ANALYZER_CARD = (
    f"flex: 0 0 380px; width: 380px; max-width: 100%; scroll-snap-align: start; "
    f"border: 1px solid {gui_colors.color_outline_default}; "
    f"border-radius: 8px; background-color: {gui_colors.color_surface_card}; "
    "overflow: hidden; text-align: left; cursor: pointer;"
)
STYLE_ANALYZER_CARD_ON = (
    f"flex: 0 0 380px; width: 380px; max-width: 100%; scroll-snap-align: start; "
    f"border: 2px solid {gui_colors.brand_primary}; "
    f"border-radius: 8px; background-color: {gui_colors.color_surface_card}; "
    "overflow: hidden; text-align: left; cursor: pointer;"
)
STYLE_ANALYZER_HEADER = (
    f"width: 100%; align-items: flex-start; gap: 16px; "
    "padding: 20px 20px 18px 24px; "
    f"border-bottom: 1px solid {gui_colors.color_outline_default}; "
    f"background-color: {gui_colors.color_surface_card};"
)
STYLE_ANALYZER_HEADER_ON = (
    f"width: 100%; align-items: flex-start; gap: 16px; "
    "padding: 20px 20px 18px 24px; "
    f"border-bottom: 1px solid {gui_colors.color_outline_default}; "
    f"background-color: {gui_colors.color_surface_tint_4};"
)
STYLE_RADIO = f"font-size: 24px; color: {gui_colors.color_text_heading};"
STYLE_RADIO_ON = f"font-size: 24px; color: {gui_colors.brand_primary};"
STYLE_ANALYZER_TITLE = (
    f"background: transparent; box-shadow: none; color: {gui_colors.color_text_heading}; "
    "font-size: 20px; font-weight: 600; line-height: 28px; "
    "padding: 0; min-height: 0; height: auto; width: 100%; justify-content: flex-start;"
)
STYLE_ANALYZER_SUB = (
    f"font-size: 14px; font-weight: 500; line-height: 24px; "
    f"color: {gui_colors.text_secondary};"
)
STYLE_ANALYZER_DETAILS = (
    "display: flex; flex-direction: column; gap: 16px; width: 100%; "
    "padding: 16px 20px 20px 24px;"
)
STYLE_ANALYZER_SECTION = (
    "width: 100%; align-items: baseline; gap: 16px; flex-wrap: nowrap;"
)
STYLE_ANALYZER_EYEBROW = (
    "width: 84px; flex: 0 0 84px; font-size: 11px; font-weight: 700; "
    "line-height: 14px; letter-spacing: 0.44px; text-transform: uppercase; "
    f"color: {gui_colors.text_secondary};"
)
STYLE_ANALYZER_ITEMS = "flex: 1; gap: 6px; min-width: 0;"
STYLE_ANALYZER_ITEM = (
    f"font-size: 12px; font-weight: 600; line-height: 18px; "
    f"color: {gui_colors.color_text_default};"
)
STYLE_MAP_SCROLL = "width: 100%; overflow-x: auto;"
STYLE_MAP_TABLE = (
    f"background-color: {gui_colors.color_dialog_surface}; "
    f"border: 0.8px solid {gui_colors.color_outline_default}; "
    "border-radius: 5px; width: max-content; min-width: 100%;"
)
STYLE_MAP_HEADER = (
    f"background-color: {gui_colors.surface_neutral}; width: 100%; "
    "box-sizing: border-box; align-items: flex-start; flex-wrap: nowrap; "
    "gap: 16px; padding: 0 12px;"
)
STYLE_MAP_HEAD = (
    "width: 196px; min-width: 196px; box-sizing: border-box; "
    "align-items: center; gap: 6px; padding: 9px 12px 12px;"
)
STYLE_MAP_LABEL = (
    "width: 100%; text-align: center; "
    f"font-size: 12px; font-weight: 600; line-height: 16px; "
    f"color: {gui_colors.color_text_default};"
)
MAP_SELECT = "map-select"
TIME_PAIR_SELECT = "time-pair-select"
STYLE_MAP_SELECT = "width: 100%; min-height: 35px;"
STYLE_MAP_ROW = (
    "width: 100%; box-sizing: border-box; align-items: center; "
    "flex-wrap: nowrap; gap: 16px; padding: 0 12px; "
    f"border-top: 0.7px solid {gui_colors.color_outline_default};"
)
STYLE_MAP_CELL = (
    "width: 196px; min-width: 196px; box-sizing: border-box; padding: 14px 12px; "
    f"font-size: 12px; font-weight: 400; line-height: 16px; "
    f"color: {gui_colors.color_text_default}; "
    "overflow: hidden; text-overflow: ellipsis; white-space: nowrap;"
)
STYLE_MANAGE_CARD = (
    "width: 399px; max-width: 90vw; padding: 24px; gap: 16px; "
    f"border-radius: 8px; background-color: {gui_colors.color_dialog_surface}; "
    "box-shadow: 0px 1px 3px #00000038;"
)
STYLE_ANALYSIS_LIST = "width: 640px; max-width: 100%; height: min(440px, 50vh);"
STYLE_NEW_PROJECT_CARD = (
    "width: 280px; padding: 24px; gap: 36px; border-radius: 8px; "
    f"background-color: {gui_colors.color_white};"
)
STYLE_PAGE_CHROME = (
    f"background-color: {gui_colors.color_surface_screen_fill}; "
    f"color: {gui_colors.color_text_default};"
)
STYLE_HEADER = (
    f"background-color: {gui_colors.color_surface_screen_fill}; "
    f"color: {gui_colors.color_text_heading}; "
    "box-shadow: none; padding: 8px 30px;"
)
# Footer symbol is 48px, padded 30px, with 32px icon buttons and 11px credit text.
STYLE_FOOTER = (
    f"background-color: {gui_colors.surface_footer}; "
    f"color: {gui_colors.color_text_on_dark}; "
    "height: 48px; min-height: 48px; padding: 0 30px; box-shadow: none; "
    "display: flex; align-items: center;"
)
STYLE_FOOTER_BAR = "justify-content: space-between; align-items: center; width: 100%;"
STYLE_FOOTER_ICON = (
    "width: 32px; height: 32px; min-width: 32px; min-height: 32px; "
    "padding: 0; border-radius: 8px;"
)
STYLE_FOOTER_CREDIT = (
    "font-size: 11px; font-weight: 400; line-height: 14px; text-align: center;"
)
STYLE_IMPORT_LEAD = (
    f"font-size: 14px; font-weight: 500; line-height: 24px; "
    f"color: {gui_colors.color_text_default};"
)
STYLE_IMPORT_LABEL = (
    f"font-size: 12px; font-weight: 600; line-height: 18px; "
    f"color: {gui_colors.color_text_default}; width: 126px;"
)
STYLE_IMPORT_ROW = "width: 100%; align-items: center; gap: 8px;"
STYLE_SEGMENT = "height: 32px; border-radius: 4px;"
STYLE_PHRASE_CARD = (
    f"width: 480px; max-width: 100%; padding: 16px; gap: 8px; "
    f"border: 1px solid {gui_colors.color_outline_default}; border-radius: 8px; "
    f"box-shadow: none; background-color: {gui_colors.color_surface_card};"
)
STYLE_PHRASE_BODY = (
    f"font-size: 12px; font-weight: 400; line-height: 18px; "
    f"color: {gui_colors.color_text_default};"
)
STYLE_PHRASE_RANGE = "width: 100%; align-items: flex-end; gap: 12px; padding-top: 16px;"
STYLE_PHRASE_END = "align-items: center; gap: 4px; padding-bottom: 16px;"
STYLE_PHRASE_CAPTION = (
    f"font-size: 11px; font-weight: 400; line-height: 14px; "
    f"color: {gui_colors.text_secondary};"
)
PHRASE_SELECT = "phrase-select"
STYLE_PHRASE_SELECT = "width: 67px;"
STYLE_PHRASE_SLIDER = "flex: 1 1 auto; min-width: 0; gap: 2px;"
STYLE_PHRASE_SCALE = "width: 100%; justify-content: space-between;"
STYLE_PHRASE_ROW = (
    "width: 100%; align-items: stretch; flex-wrap: nowrap; gap: 0; "
    "container-type: inline-size;"
)
STYLE_PHRASE_CHART = (
    f"flex: 1 1 auto; min-width: 0; background-color: {gui_colors.color_dialog_surface}; "
    f"border: 0.7px solid {gui_colors.outline_input}; "
    "border-radius: 8px 0 0 8px; padding: 16px;"
)
STYLE_PHRASE_PLOT = "width: 100%; height: 100%;"
STYLE_PHRASE_SIDEBAR = (
    f"background-color: {gui_colors.color_surface_sidebar}; "
    f"border: 0.7px solid {gui_colors.outline_input}; border-left: none; "
    "border-radius: 0 8px 8px 0; padding: 0; gap: 0; "
    "align-items: stretch; overflow: hidden;"
)
STYLE_PHRASE_KEYWORD = (
    f"width: 100%; height: 245px; margin-top: auto; box-sizing: border-box; "
    f"background-color: {gui_colors.color_surface_tint_4}; "
    f"border-top: 0.7px solid {gui_colors.outline_input}; "
    "border-radius: 0 0 8px 0; padding: 36px 22px 0; gap: 12px;"
)
STYLE_PHRASE_KEYWORD_LINES = "width: 100%; gap: 0;"
STYLE_PHRASE_KEYWORD_LABEL = (
    f"font-size: 12px; font-weight: 600; line-height: 18px; "
    f"color: {gui_colors.color_text_default};"
)
STYLE_PHRASE_SEARCH = "width: 100%;"
STYLE_PHRASE_LENGTHS = (
    "width: 100%; gap: 24px; align-items: flex-start; padding: 32px 20px 16px;"
)
STYLE_PHRASE_CHIPS = "gap: 12px; align-items: flex-start;"
STYLE_PHRASE_CHECK = "width: 10px; height: 10px; flex: none;"
STYLE_PHRASE_CHIP = (
    f"align-items: center; flex-wrap: nowrap; gap: 6px; height: 24px; "
    f"padding: 0 10px 0 8px; border-radius: 999px; cursor: pointer; "
    f"background-color: {gui_colors.color_surface_card}; "
    f"border: 1px solid {gui_colors.chart_color_6};"
)
STYLE_PHRASE_CHIP_LABEL = (
    f"font-size: 11px; font-weight: 400; line-height: 14px; "
    f"letter-spacing: 0.22px; color: {gui_colors.color_text_default};"
)
STYLE_LOADING_TITLE = (
    f"font-size: 12px; font-weight: 600; line-height: 18px; text-align: center; "
    f"color: {gui_colors.color_text_default}; width: 100%;"
)
STYLE_LOADING_SHELL = "width: 100%; align-items: stretch; justify-content: center;"
STYLE_LOADING_CHART = (
    f"flex: 1 1 auto; max-width: 820px; min-height: 430px; "
    f"align-items: center; justify-content: center; "
    f"background-color: {gui_colors.color_dialog_surface}; "
    f"border: 0.7px solid {gui_colors.color_outline_default}; "
    "border-radius: 8px 0 0 8px;"
)
STYLE_LOADING_RAIL = (
    "width: 140px; min-height: 430px; "
    f"background-color: {gui_colors.color_surface_sidebar}; "
    f"border: 0.7px solid {gui_colors.color_outline_default}; border-left: none; "
    "border-radius: 0 8px 8px 0;"
)
STYLE_LOADING_BOARD = "height: auto; width: 100%;"
STYLE_LOADING_MESSAGE = (
    f"font-size: 14px; font-weight: 500; line-height: 24px; text-align: center; "
    f"color: {gui_colors.text_secondary}; margin-top: 16px;"
)
STYLE_HIDDEN = "display: none;"  # base_dashboard loading swap
STYLE_BLOCK = "display: block;"
STYLE_MAX_WIDTH_800 = "max-width: 800px"  # ngrams
STYLE_HEIGHT_300 = "height: 300px"  # hashtags charts
STYLE_HEIGHT_350 = "height: 350px"
STYLE_HEIGHT_400 = "height: 400px"  # ngrams
STYLE_HEIGHT_500 = "height: 500px"  # base_dashboard / ngrams
STYLE_CONTENT_DEFAULT = "height: 80vh; width: 100%"  # GuiPage.centered_content
STYLE_CONTENT_AUTO_PAD_2 = "height: auto; width: 100%; padding: 2rem"  # start
STYLE_CONTENT_NARROW = f"{STYLE_CONTENT_DEFAULT}; max-width: 800px; margin: 0 auto"
STYLE_CONTENT_WIDE_PAD_1 = "height: auto; width: 100%; max-width: 1200px; margin: 0 auto; padding: 1rem"  # dataset_preview
STYLE_CONTENT_WIDE_PAD_2 = "height: auto; width: 100%; max-width: 1200px; margin: 0 auto; padding: 2rem"  # analysis_config_and_run
# Time Coordination dashboard, laid out like the Figma Time Analysis frame.
STYLE_TIME_ROW = (
    "width: 100%; align-items: stretch; flex-wrap: nowrap; gap: 0; "
    "box-sizing: border-box; padding: 14px 14px 8px;"
)
STYLE_TIME_CHART = (
    f"flex: 1; min-width: 0; overflow: hidden; box-sizing: border-box; "
    f"background: {gui_colors.color_dialog_surface}; "
    f"border: 0.7px solid {gui_colors.color_outline_default}; "
    "border-radius: 8px 0 0 8px;"
)
STYLE_TIME_INTRO = (
    "width: 100%; gap: 6px; padding: 24px 24px 16px; align-items: flex-start;"
)
STYLE_TIME_EYEBROW = (
    "font-size: 11px; font-weight: 700; line-height: 14px; "
    "letter-spacing: 0.44px; text-transform: uppercase; "
    f"color: {gui_colors.color_text_heading};"
)
STYLE_TIME_TITLE = (
    "font-size: 20px; font-weight: 600; line-height: 28px; "
    f"color: {gui_colors.color_text_default};"
)
STYLE_TIME_BODY = (
    "width: 480px; max-width: 100%; font-size: 12px; font-weight: 600; "
    f"line-height: 18px; color: {gui_colors.text_secondary};"
)
STYLE_TIME_RULE = f"width: 100%; height: 0; border-top: 0.7px solid {gui_colors.color_outline_default};"
STYLE_TIME_PLOT = "flex: 1; min-height: 0; width: 100%;"
STYLE_TIME_KEY = (
    "width: 100%; height: 39px; align-items: center; justify-content: center; "
    "gap: 20px; flex-wrap: nowrap;"
)
STYLE_TIME_KEY_ITEM = "align-items: center; gap: 6px; flex-wrap: nowrap;"
STYLE_TIME_KEY_DOT = (
    f"width: 10px; height: 10px; border-radius: 5px; flex: none; "
    f"background: {gui_colors.chart_color_2};"
)
STYLE_TIME_KEY_LINE = (
    f"width: 16px; height: 4px; border-radius: 2px; flex: none; "
    f"background: {gui_colors.chart_color_1};"
)
STYLE_TIME_KEY_LABEL = (
    "font-size: 12px; font-weight: 600; line-height: 18px; white-space: nowrap; "
    f"color: {gui_colors.text_secondary};"
)
STYLE_TIME_SIDEBAR = (
    f"overflow: hidden; box-sizing: border-box; align-items: stretch; gap: 0; "
    f"background: {gui_colors.color_surface_sidebar}; "
    f"border: 0.7px solid {gui_colors.color_outline_default}; border-left: none; "
    "border-radius: 0 8px 8px 0;"
)
STYLE_TIME_FILTERS = "width: 100%; padding: 20px 16px; align-items: stretch;"
STYLE_TIME_FILTER_CARD = (
    f"width: 100%; gap: 6px; align-items: flex-start; "
    f"background: {gui_colors.color_surface_card}; padding: 12px 12px 14px;"
)
STYLE_TIME_LABEL = (
    "font-size: 12px; font-weight: 600; line-height: 18px; "
    f"color: {gui_colors.color_text_default};"
)
STYLE_TIME_SLIDER_ROW = (
    "width: 100%; align-items: center; flex-wrap: nowrap; gap: 10px;"
)
STYLE_TIME_SLIDER = "flex: 1; min-width: 0;"
STYLE_TIME_SLIDER_VALUE = (
    f"width: 36px; height: 24px; flex: none; box-sizing: border-box; "
    f"display: flex; align-items: center; justify-content: center; "
    f"border: 1px solid {gui_colors.outline_input}; border-radius: 8px; "
    f"background: {gui_colors.color_surface_card}; "
    "font-size: 12px; font-weight: 600; line-height: 18px; "
    f"color: {gui_colors.color_text_default};"
)
STYLE_TIME_SPACER = "width: 10px; height: 8px;"
STYLE_TIME_CHIPS = "gap: 8px; align-items: flex-start; padding-top: 4px;"
STYLE_TIME_CHIP_ON = (
    "width: 108px; height: 24px; box-sizing: border-box; align-items: center; "
    "flex-wrap: nowrap; gap: 6px; padding: 0 10px 0 8px; border-radius: 999px; "
    f"cursor: pointer; background: {gui_colors.color_surface_sidebar}; "
    f"border: 1px solid {gui_colors.brand_secondary};"
)
STYLE_TIME_CHIP_OFF = (
    "width: 108px; height: 24px; box-sizing: border-box; align-items: center; "
    "flex-wrap: nowrap; gap: 6px; padding: 0 10px 0 8px; border-radius: 999px; "
    f"cursor: pointer; background: {gui_colors.color_surface_card}; "
    f"border: 1px solid {gui_colors.outline_strong};"
)
STYLE_TIME_CHECK = "width: 10px; height: 10px; flex: none;"
STYLE_TIME_CHIP_LABEL = (
    "font-size: 11px; font-weight: 400; line-height: 14px; letter-spacing: 0.22px; "
    "white-space: nowrap; "
    f"color: {gui_colors.color_text_default};"
)
STYLE_TIME_CHIP_LABEL_OFF = (
    "font-size: 11px; font-weight: 400; line-height: 14px; letter-spacing: 0.22px; "
    "white-space: nowrap; "
    f"color: {gui_colors.text_secondary};"
)
STYLE_TIME_PAIR = (
    "width: 100%; flex: 1; box-sizing: border-box; margin-top: auto; gap: 12px; "
    "align-items: flex-start; padding: 20px 16px 24px; "
    f"background: {gui_colors.color_surface_tint_4}; "
    f"border-top: 0.7px solid {gui_colors.color_outline_default};"
)
STYLE_TIME_PAIR_EMPTY = (
    "width: 100%; font-size: 12px; font-weight: 600; line-height: 18px; "
    f"color: {gui_colors.status_negative};"
)
STYLE_TIME_PAIR_CHOSEN = (
    "width: 100%; font-size: 12px; font-weight: 600; line-height: 18px; "
    f"color: {gui_colors.color_text_default};"
)
STYLE_TIME_SELECT = "width: 100%;"
STYLE_TIME_PAIR_ACTIONS = "width: 100%; justify-content: flex-end; padding-top: 8px;"
STYLE_TIME_NEXT = "height: 32px; min-height: 32px; padding: 0 12px; border-radius: 4px;"
STYLE_CLEAR = ""  # clear prior inline style (run_step step labels)


PHRASE_CHART = "phrase-chart"
PHRASE_SEARCH = "phrase-search"
PHRASE_SIDEBAR = "phrase-sidebar"


def style_phrase_dot(color: str) -> str:
    """10px series dot on a Phrases dashboard length chip."""
    return f"width: 10px; height: 10px; border-radius: 5px; background: {color};"


def style_legend_swatch(color: str) -> str:
    """Inline style for a legend line swatch (time_coordination dashboard)."""
    return f"width:18px;height:4px;border-radius:2px;background:{color};"


def style_time_line(color: str, *, dim: bool) -> str:
    """16px series line on a Time Coordination group-size chip."""
    opacity = "0.35" if dim else "1"
    return (
        "width: 16px; height: 4px; border-radius: 2px; flex: none; "
        f"background: {color}; opacity: {opacity};"
    )


# ---------------------------------------------------------------------------
# Page-level CSS blobs — ui.add_head_html / ui.add_css (not .style()).
# ---------------------------------------------------------------------------
# Quasar gives every filled colored button the text-white class, and that
# rule sits in the quasar_importants layer. An unlayered override cannot beat it.
# The theme layer is declared first, so its important color wins.
CSS_PHRASE_SELECT = f"""
            .phrase-select.q-field {{
                padding-bottom: 0;
            }}
            .phrase-select .q-field__bottom,
            .phrase-select .q-field__append {{
                display: none;
            }}
            .phrase-select.q-field--outlined .q-field__control {{
                height: 25px;
                min-height: 25px;
                border-radius: 8px;
                background: {gui_colors.color_surface_card};
                padding: 0 10px 0 12px;
            }}
            .phrase-select.q-field--outlined .q-field__control:before,
            .phrase-select.q-field--outlined .q-field__control:hover:before {{
                border: 1px solid {gui_colors.outline_input};
                border-radius: 8px;
            }}
            .phrase-select .q-field__native {{
                font-size: 12px;
                font-weight: 600;
                line-height: 18px;
                color: {gui_colors.color_text_default};
                min-height: 25px;
                padding: 0;
            }}
        """
_MAP_CHEVRON = (
    "data:image/svg+xml,"
    "%3Csvg xmlns='http://www.w3.org/2000/svg' width='9.5' height='5.81066' "
    "viewBox='0 0 9.5 5.81066' fill='none'%3E"
    "%3Cpath d='M0.75 0.75L4.73498 4.75L8.75 0.75' "
    f"stroke='{gui_colors.outline_input.replace('#', '%23')}' "
    "stroke-width='1.5' stroke-linecap='round'/%3E%3C/svg%3E"
)
CSS_MAP_SELECT = f"""
            .map-select.q-field {{
                padding-bottom: 0;
            }}
            .map-select .q-field__bottom {{
                display: none;
            }}
            .map-select.q-field--outlined .q-field__control {{
                height: 35px;
                min-height: 35px;
                border-radius: 8px;
                background: {gui_colors.color_surface_card};
                padding: 0 10px 0 12px;
            }}
            .map-select.q-field--outlined .q-field__control:before,
            .map-select.q-field--outlined .q-field__control:hover:before {{
                border: 1px solid {gui_colors.outline_input};
                border-radius: 8px;
            }}
            .map-select .q-field__native,
            .map-select .q-field__input {{
                font-size: 14px;
                font-weight: 500;
                line-height: 24px;
                color: {gui_colors.color_text_default};
                min-height: 35px;
                padding: 0;
            }}
            .map-select .q-field__marginal {{
                height: 35px;
            }}
            .map-select .q-select__dropdown-icon {{
                font-size: 0;
                width: 10px;
                height: 6px;
                min-width: 10px;
                color: transparent;
                border: 0;
                background: url("{_MAP_CHEVRON}") center / 9.5px 5.81px no-repeat;
            }}
            .time-pair-select {{
                min-width: 0;
                max-width: 100%;
            }}
            .time-pair-select .q-field__control,
            .time-pair-select .q-field__control-container {{
                min-width: 0;
                overflow: hidden;
            }}
            .time-pair-select .q-field__native,
            .time-pair-select .q-field__input {{
                font-size: 12px;
                font-weight: 400;
                line-height: 35px;
                height: 35px;
                min-height: 35px;
                min-width: 0;
                padding: 0;
                overflow: hidden;
                text-overflow: ellipsis;
                white-space: nowrap;
            }}
        """
CSS_ACCENT_BUTTON_LABEL = f"""
            @layer theme {{
                .q-btn.bg-accent,
                .q-btn.bg-warning,
                .q-notification.bg-warning,
                .q-notification.bg-warning .q-notification__message,
                .q-notification.bg-warning .q-icon {{
                    color: {gui_colors.color_text_default} !important;
                }}
            }}
        """
CSS_BUTTON_SPINNER = f"""
            .q-btn.q-btn--outline .q-spinner {{
                color: {gui_colors.color_text_default};
            }}
            .q-btn .q-spinner-mat .path {{
                stroke-dasharray: 89, 200;
                animation-delay: -0.75s;
            }}
        """
HEAD_HTML_STICKY_TABLE = f"""
            <style>
                .my-sticky-table {{
                    height: 325px;
                    border: 1px solid {gui_colors.color_outline_default};
                    border-radius: 8px;
                }}
                .my-sticky-table thead tr th {{
                    position: sticky;
                    z-index: 1;
                    height: 35px;
                    text-align: left !important;
                    font-weight: 600;
                    background-color: {gui_colors.color_white};
                }}
                .my-sticky-table thead tr:first-child th {{
                    top: 0;
                }}
                .my-sticky-table thead tr th,
                .my-sticky-table tbody tr td {{
                    font-size: 12px;
                    line-height: 16px;
                }}
                .my-sticky-table tbody tr td {{
                    height: 44px;
                }}
                .my-sticky-table th:nth-child(2),
                .my-sticky-table td:nth-child(2) {{
                    width: 37.5%;
                }}
                .my-sticky-table th:nth-child(3),
                .my-sticky-table td:nth-child(3) {{
                    width: 27%;
                }}
                .my-sticky-table th:nth-child(4),
                .my-sticky-table td:nth-child(4),
                .my-sticky-table th:nth-child(5),
                .my-sticky-table td:nth-child(5) {{
                    width: 15%;
                }}
                .my-sticky-table tbody tr.selected td {{
                    background-color: {gui_colors.color_row_selected};
                }}
                .my-sticky-table tbody tr td:nth-child(2) {{
                    color: {gui_colors.color_text_heading};
                }}
            </style>
        """  # pages/start.py projects table

CSS_HASHTAGS_GRID = """
            .ag-row {
                cursor: pointer !important;
            }
            .ag-row-hover {
                background-color: #e3f2fd !important;
            }
            """  # dashboards/hashtags/dashboard.py

CSS_PREVIEW_GRID = f"""
            .preview-grid .ag-header,
            .preview-grid .ag-header-cell {{
                background-color: {gui_colors.surface_neutral};
            }}
        """  # pages/dataset_preview.py

TIME_CHART = "time-chart"
TIME_SIDEBAR = "time-sidebar"
TIME_PLOT = "time-plot"
CSS_TIME_LAYOUT = """
            .time-chart { height: 700px; }
            .time-sidebar { width: 222px; flex: 0 0 222px; height: 700px; }
            .time-plot .nicegui-echart { width: 100%; height: 100%; }
        """
CSS_PHRASE_LAYOUT = """
            .phrase-chart { height: 512px; }
            .phrase-chart .nicegui-echart { width: 100%; height: 100%; }
            .phrase-sidebar { width: 223px; flex: 0 0 223px; height: 512px; }
            @container (min-width: 1100px) {
                .phrase-sidebar { width: 240px; flex-basis: 240px; height: 720px; }
                .phrase-chart { height: 720px; }
            }
        """  # dashboards/ngrams/dashboard.py
CSS_PHRASE_SEARCH = f"""
            .phrase-search.q-field {{
                padding-bottom: 0;
            }}
            .phrase-search .q-field__bottom {{
                display: none;
            }}
            .phrase-search.q-field--outlined .q-field__control {{
                height: 35px;
                min-height: 35px;
                border-radius: 0;
                background: {gui_colors.color_dialog_surface};
                padding: 0 12px;
            }}
            .phrase-search.q-field--outlined .q-field__control:before,
            .phrase-search.q-field--outlined .q-field__control:hover:before {{
                border: 1px solid {gui_colors.outline_input};
                border-radius: 0;
            }}
            .phrase-search .q-field__native {{
                font-size: 14px;
                font-weight: 400;
                line-height: 20px;
                color: {gui_colors.color_text_default};
                min-height: 35px;
                padding: 0;
            }}
            .phrase-search .q-field__marginal {{
                height: 35px;
            }}
        """  # dashboards/ngrams/dashboard.py

CSS_NGRAMS_GRID = """
            .ag-tooltip {
                white-space: normal !important;
                max-width: 450px !important;
                word-wrap: break-word !important;
            }
            .clickable-user-cell:hover {
                font-weight: 600 !important;
            }
        """  # dashboards/ngrams/dashboard.py
