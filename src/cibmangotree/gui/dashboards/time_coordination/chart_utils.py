"""ECharts network plot defaults, click payload helpers, and series builders."""

import math

import networkx as nx

from cibmangotree.gui.theme import gui_colors

# Slightly above ECharts' default (12) so hovered account names stay readable.
NODE_LABEL_FONT_SIZE = 14

# Edge colors on the displayed (cut) graph, by max endpoint degree N:
# Grey for 1:1 (distinct from default ECharts node blue); warmer colors as N grows.
EDGE_GROUP_PAIR = "pair"
EDGE_GROUP_2_5 = "g2_5"
EDGE_GROUP_6_10 = "g6_10"
EDGE_GROUP_11_20 = "g11_20"

# (group_key, color, label) — keys used for visibility toggles.
EDGE_COLOR_LEGEND = (
    (EDGE_GROUP_PAIR, gui_colors.chart_color_6, "1:1"),
    (EDGE_GROUP_2_5, gui_colors.chart_color_5, "2–5"),
    (EDGE_GROUP_6_10, gui_colors.chart_color_3, "6–10"),
    (EDGE_GROUP_11_20, gui_colors.chart_color_4, "11–20"),
)

ALL_EDGE_GROUPS = frozenset(key for key, _color, _label in EDGE_COLOR_LEGEND)


# Grab / Magnify Toggle
TOOL_MAGNIFY = "magnify"
TOOL_GRAB = "grab"
TOOL_OPTIONS = {TOOL_MAGNIFY: "Magnify", TOOL_GRAB: "Grab"}
ROAM_BY_TOOL = {TOOL_MAGNIFY: "scale", TOOL_GRAB: True}

# Zoom Slider for Time Coordination Visual
ZOOM_MIN = 0.25
ZOOM_MAX = 8.0
ZOOM_SLIDER_MIN = math.log2(ZOOM_MIN)
ZOOM_SLIDER_MAX = math.log2(ZOOM_MAX)
ZOOM_SLIDER_STEP = 0.25

ECHART_GRAPH_DEFAULTS = {
    "type": "graph",
    "layout": "force",
    "symbolSize": 28,
    "roam": "scale",  # zoom only — pan/drag was swallowing edge clicks
    "roamTrigger": "global",
    "scaleLimit": {"min": ZOOM_MIN, "max": ZOOM_MAX},
    "label": {
        "show": False,
        "position": "right",
        "formatter": "{b}",
        "fontSize": NODE_LABEL_FONT_SIZE,
    },
    "edgeLabel": {"show": False},
    "lineStyle": {"opacity": 0.9, "width": 8, "curveness": 0.2},
    "edgeSymbol": ["none", "none"],
    "force": {
        "repulsion": 140,
        "edgeLength": [60, 160],
    },
    "itemStyle": {"color": gui_colors.chart_color_2},
    "animationDurationUpdate": 0,
    # Dim unrelated nodes/edges on hover; labels are toggled by NETWORK_HOVER_*_JS.
    "emphasis": {
        "focus": "adjacency",
        "lineStyle": {"width": 14},
    },
}

# Browser-side handler for ECharts graph clicks (passed to NiceGUI's js_handler).
# The raw chart:click payload is huge and not JSON-serializable to Python, so this
# strips it down and emit()s only what we need: edge source/target or node name.
NETWORK_CLICK_JS = """
(evt) => {
    if (!evt || evt.componentType !== 'series') return;
    if (evt.dataType === 'edge') {
        const d = evt.data || {};
        emit({
            dataType: 'edge',
            name: evt.name || '',
            source: d.source,
            target: d.target,
        });
    } else if (evt.dataType === 'node') {
        emit({ dataType: 'node', name: evt.name || '' });
    }
}
"""


def network_hover_show_labels_js(chart_id: int) -> str:
    """Client-only hover handler: show labels on the edge's endpoint nodes."""
    return f"""
(evt) => {{
    const c = getElement({chart_id}).chart;
    if (!c || !evt || evt.componentType !== 'series') return;
    const series = (c.getOption().series || [])[0];
    if (!series || !series.data) return;
    let names = [];
    if (evt.dataType === 'edge') {{
        const d = evt.data || {{}};
        names = [d.source, d.target];
    }} else if (evt.dataType === 'node') {{
        names = [evt.name || (evt.data && evt.data.name)];
    }} else {{
        return;
    }}
    const nameSet = new Set(names.filter((n) => n != null).map(String));
    const data = series.data.map((n) => {{
        const id = String(n.id != null ? n.id : n.name);
        const show = nameSet.has(id) || nameSet.has(String(n.name));
        return Object.assign({{}}, n, {{
            label: {{
                show: show,
                position: 'right',
                formatter: '{{b}}',
                fontSize: {NODE_LABEL_FONT_SIZE},
            }},
        }});
    }});
    c.setOption({{ series: [{{ data: data }}] }}, {{ lazyUpdate: true }});
}}
"""


def network_hover_clear_labels_js(chart_id: int) -> str:
    """Client-only handler: hide all node labels when the pointer leaves."""
    return f"""
() => {{
    const c = getElement({chart_id}).chart;
    if (!c) return;
    const series = (c.getOption().series || [])[0];
    if (!series || !series.data) return;
    const data = series.data.map((n) => Object.assign({{}}, n, {{
        label: {{
            show: false,
            position: 'right',
            formatter: '{{b}}',
            fontSize: {NODE_LABEL_FONT_SIZE},
        }},
    }}));
    c.setOption({{ series: [{{ data: data }}] }}, {{ lazyUpdate: true }});
}}
"""


def network_roam_zoom_js(chart_id: int) -> str:
    """Emit the chart's absolute zoom after a wheel/pinch zoom."""
    return f"""
(evt) => {{
    if (!evt || evt.zoom == null) return;
    const c = getElement({chart_id}).chart;
    if (!c) return;
    const series = (c.getOption().series || [])[0];
    if (!series || series.zoom == null) return;
    emit(series.zoom);
}}
"""


def resolve_node_ref(ref, nodes: list | None = None) -> str | None:
    """Map an ECharts node id/index to a username string."""
    if ref is None:
        return None
    if isinstance(ref, str):
        return ref
    if isinstance(ref, int):
        if nodes is not None and 0 <= ref < len(nodes):
            return str(nodes[ref])
        return None
    return str(ref)


def users_from_edge_payload(args, nodes: list | None = None) -> tuple[str, str] | None:
    """Parse a network chart click payload into (user0, user1)."""
    if isinstance(args, list) and args:
        args = args[0]
    if not isinstance(args, dict):
        return None

    data_type = args.get("dataType")
    name = args.get("name") or ""

    if data_type == "edge":
        source = resolve_node_ref(args.get("source"), nodes)
        target = resolve_node_ref(args.get("target"), nodes)
        data = args.get("data")
        if (source is None or target is None) and isinstance(data, dict):
            source = source or resolve_node_ref(data.get("source"), nodes)
            target = target or resolve_node_ref(data.get("target"), nodes)
        if source is not None and target is not None:
            return source, target

    if isinstance(name, str) and ">" in name:
        left, right = name.split(">", 1)
        return left.strip(), right.strip()
    return None


def edge_is_one_to_one(G: nx.Graph, u, v) -> bool:
    """True when the edge is an isolated pair in G (both endpoints degree 1)."""
    return G.degree[u] == 1 and G.degree[v] == 1


def edge_group_for_link(G: nx.Graph, u, v) -> str:
    """Group key by max endpoint degree on the displayed graph."""
    n = max(G.degree[u], G.degree[v])
    if n <= 1:
        return EDGE_GROUP_PAIR
    if n <= 5:
        return EDGE_GROUP_2_5
    if n <= 10:
        return EDGE_GROUP_6_10
    return EDGE_GROUP_11_20


def edge_color_for_link(G: nx.Graph, u, v) -> str:
    """Color by max endpoint degree on the displayed graph."""
    group = edge_group_for_link(G, u, v)
    for key, color, _label in EDGE_COLOR_LEGEND:
        if key == group:
            return color
    return gui_colors.chart_color_5


def apply_edge_group_visibility(
    series: list, visible_groups: set[str] | frozenset[str]
):
    """Return a series copy with only links whose edgeGroup is visible.

    Nodes are unchanged so layout context remains when groups are toggled off.
    """
    if not series:
        return series
    out = []
    for s in series:
        links = s.get("links") or []
        filtered = [lk for lk in links if lk.get("edgeGroup") in visible_groups]
        out.append({**s, "links": filtered})
    return out


def plot_subgraph_echart(G: nx.Graph, roam="scale"):
    nodes = list(G.nodes())
    data = [{"name": node, "id": node} for node in nodes]
    links = []
    for edge in G.edges():
        u, v = edge[0], edge[1]
        weight = G.edges[edge].get("norm_weight", 1.0)
        group = edge_group_for_link(G, u, v)
        links.append(
            {
                "source": u,
                "target": v,
                "name": f"{u} > {v}",
                "value": float(weight),
                "edgeGroup": group,
                "lineStyle": {"color": edge_color_for_link(G, u, v)},
            }
        )
    series = [dict(ECHART_GRAPH_DEFAULTS, data=data, links=links, roam=roam)]
    return series


def slider_to_zoom(value: float) -> float:
    """Set slider position (log2) -> ECharts zoom factor set to scaleLimit"""
    return min(max(2.0 ** float(value), ZOOM_MIN), ZOOM_MAX)


def zoom_to_slider(zoom: float) -> float:
    """Set ECharts zoom factor -> slider position (log2)"""
    return round(math.log2(min(max(float(zoom), ZOOM_MIN), ZOOM_MAX)), 2)


def with_roam(series: list, roam) -> list:
    """Returns a series copy with the given ECharts roam mode."""
    return [{**s, "roam": roam} for s in series or []]
