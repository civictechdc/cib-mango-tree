"""
Framework-agnostic ECharts figure builders for the n-grams analyzer.

These functions accept a Polars DataFrame and return an ECharts option dict.
They have no dependency on Shiny, Dash, or NiceGUI.
"""

import random

import polars as pl
from pydantic import BaseModel, Field

from cibmangotree.analyzers.ngrams.ngrams_base.interface import (
    COL_NGRAM_ID,
    COL_NGRAM_LENGTH,
)
from cibmangotree.analyzers.ngrams.ngrams_stats.interface import (
    COL_NGRAM_DISTINCT_POSTER_COUNT,
    COL_NGRAM_TOTAL_REPS,
    COL_NGRAM_WORDS,
)
from cibmangotree.gui.theme import (
    gui_colors,
)


class SamplingMetadata(BaseModel):
    """Metadata about data sampling applied before visualization."""

    total_count: int = Field(...)
    sampled_count: int = Field(...)
    is_sampled: bool = Field(...)
    strategy: str = Field(...)

    @property
    def sampling_message(self) -> str:
        if not self.is_sampled:
            return f"Showing all {self.total_count:,} n-grams."
        return (
            f"Showing top {self.sampled_count:,} of {self.total_count:,} n-grams "
            f"(by frequency). Click 'Show all' to load the complete dataset."
        )


def sample_ngram_data(
    df: pl.DataFrame,
    max_points: int = 50000,
    sort_column: str = COL_NGRAM_TOTAL_REPS,
) -> tuple[pl.DataFrame, SamplingMetadata]:
    total_count = len(df)

    if total_count <= max_points:
        return df, SamplingMetadata(
            total_count=total_count,
            sampled_count=total_count,
            is_sampled=False,
            strategy="none",
        )

    sampled = df.sort(sort_column, descending=True).head(max_points)

    return sampled, SamplingMetadata(
        total_count=total_count,
        sampled_count=max_points,
        is_sampled=True,
        strategy="top_by_frequency",
    )


def phrase_length_color(length: int) -> str:
    """Series color for a phrase-length chip on the Phrases dashboard."""
    if length <= 3:
        return gui_colors.chart_color_2
    if length <= 6:
        return gui_colors.chart_color_4
    if length <= 8:
        return gui_colors.chart_color_5
    return gui_colors.chart_color_3


def plot_scatter_echart(
    data: pl.DataFrame,
    enable_large_mode: bool = True,
) -> dict:
    rng = random.Random(42)
    jitter_factor = 0.05

    jitter = pl.Series(
        [1 + rng.uniform(-jitter_factor, jitter_factor) for _ in range(len(data))]
    )

    data = data.with_columns(
        (pl.col(COL_NGRAM_TOTAL_REPS) * jitter).alias("total_reps_jittered")
    )

    n_values = (
        data.select(pl.col(COL_NGRAM_LENGTH).unique().sort()).to_series().to_list()
    )

    series = []
    for n in n_values:
        subset = data.filter(pl.col(COL_NGRAM_LENGTH) == n)
        series_data = [
            {
                "value": [
                    row[COL_NGRAM_DISTINCT_POSTER_COUNT],
                    row["total_reps_jittered"],
                ],
                "ngram_id": row[COL_NGRAM_ID],
                "words": row[COL_NGRAM_WORDS],
                "total_reps": row[COL_NGRAM_TOTAL_REPS],
            }
            for row in subset.iter_rows(named=True)
        ]
        series_color = phrase_length_color(n)
        series_config = {
            "name": f"{n}-gram",
            "type": "scatter",
            "color": series_color,
            "symbolSize": 11,
            "itemStyle": {
                "color": series_color,
                "opacity": 0.7,
                "borderColor": gui_colors.chart_border,
                "borderWidth": 0.5,
            },
            "emphasis": {
                "itemStyle": {
                    "color": gui_colors.chart_highlight,
                    "opacity": 1.0,
                    "borderColor": gui_colors.chart_border,
                    "borderWidth": 1,
                    "shadowBlur": 10,
                    "shadowColor": gui_colors.chart_shadow,
                },
                "scale": 1.5,
            },
            "data": series_data,
        }

        if enable_large_mode:
            series_config.update(
                {
                    "large": True,
                    "largeThreshold": 2000,
                    "progressive": 2000,
                    "progressiveThreshold": 10000,
                }
            )

        series.append(series_config)

    option = {
        "title": {
            "text": "Repeated Phrases in the Dataset",
            "subtext": (
                "Each dot represents a phrase that is repeated in the dataset. "
                "Click on a dot to see the phrase and which account posted it."
            ),
            "subtextStyle": {"fontSize": 12, "fontWeight": 600, "width": 530},
        },
        "tooltip": {
            "trigger": "item",
            ":formatter": """function(params) {
                var d = params.data;
                return '<b>N-gram:</b> ' + d.words
                    + '<br/><b>Frequency:</b> ' + d.total_reps
                    + '<br/><b>Unique accounts:</b> ' + params.value[0];
            }""",
        },
        "toolbox": {
            "feature": {
                "dataZoom": {},
                "brush": {"type": ["rect", "polygon", "clear"]},
            },
        },
        "legend": {"show": False},
        "grid": {"top": 168, "right": 24, "bottom": 72, "left": 64},
        "xAxis": {
            "type": "log",
            "min": 0.5,
            "name": "Number of unique accounts that posted the repeated phrase",
            "nameLocation": "middle",
            "nameGap": 30,
            "nameTextStyle": {"fontSize": 14},
            "axisLabel": {
                ":formatter": "function(value) { return value >= 1 ? value : ''; }",
                "fontSize": 12,
            },
        },
        "yAxis": {
            "type": "log",
            "min": 0.5,
            "name": "Number of times the repeated phrase was posted",
            "nameLocation": "middle",
            "nameGap": 40,
            "nameTextStyle": {"fontSize": 14},
            "axisLabel": {
                ":formatter": "function(value) { return value >= 1 ? value : ''; }",
                "fontSize": 12,
            },
        },
        "series": series,
    }

    if enable_large_mode:
        option.update(
            {
                "animation": False,
                "animationThreshold": 5000,
                "hoverLayerThreshold": 10000,
            }
        )

    return option
