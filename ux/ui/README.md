# UI style

[`tokens.css`](tokens.css) is the authoritative source of truth for GUI style: color, type, spacing, radius, shadow, surfaces, and the Quasar rules in that file.

The NiceGUI app does not load this file. `src/cibmangotree/gui/theme.py` mirrors the values. When they disagree, `tokens.css` wins. Change this file first, then update `theme.py`. See [Styling](../../docs/guides/contributing/styling.md).
