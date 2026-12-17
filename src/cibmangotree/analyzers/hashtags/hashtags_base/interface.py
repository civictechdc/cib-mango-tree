from cibmangotree.analyzer_interface import (
    AnalyzerInput,
    AnalyzerInterface,
    AnalyzerOutput,
    AnalyzerParam,
    InputColumn,
    OutputColumn,
)
from cibmangotree.analyzer_interface.params import TimeBinningParam

PRIMARY_OUTPUT_DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"

COL_AUTHOR_ID = "Unique UserID"
COL_TIME = "Timestamp"
COL_POST = "Post Content"

PARAM_TIME_WINDOW = "time_window"

OUTPUT_GINI = "hashtag_analysis"
OUTPUT_COL_USERS = "users"
OUTPUT_COL_TIMESPAN = "timewindow_start"
OUTPUT_COL_GINI = "gini"
OUTPUT_COL_COUNT = "count"
OUTPUT_COL_HASHTAGS = "hashtags"

# Secondary analyzer output columns
SECONDARY_COL_USERS_ALL = "users_all"
SECONDARY_COL_HASHTAG_PERC = "hashtag_perc"

interface = AnalyzerInterface(
    id="hashtags",
    version="0.1.0",
    name="Hashtag Test",
    short_description="Looks for hashtags used across posts",
    long_description="""
COUNTS
- How many accounts used it
- Number of times each hashtag appears

LANGUAGES
- Any language
- Treats different capitalizations of the same hashtag as one
  """,
    input=AnalyzerInput(
        columns=[
            InputColumn(
                name=COL_AUTHOR_ID,
                data_type="identifier",
                description="The unique identifier of the author of the message",
                name_hints=[
                    "author",
                    "user",
                    "poster",
                    "username",
                    "screen_name",
                    "screen name",
                    "user name",
                    "name",
                    "email",
                ],
            ),
            InputColumn(
                name=COL_POST,
                data_type="text",
                description="The column containing the tweet and hashtags associated with the message",
                name_hints=["text", "tweet", "post", "tweet_post", "message"],
            ),
            InputColumn(
                name=COL_TIME,
                data_type="datetime",
                description="The timestamp of the message",
                name_hints=[
                    "time",
                    "timestamp",
                    "date",
                    "datetime",
                    "created",
                    "created_at",
                ],
            ),
        ]
    ),
    params=[
        AnalyzerParam(
            id=PARAM_TIME_WINDOW,
            human_readable_name="Time window of analysis",
            description=(
                "How long each window is. Hashtags in each window are scored together."
            ),
            type=TimeBinningParam(),
        )
    ],
    outputs=[
        AnalyzerOutput(
            id=OUTPUT_GINI,
            name="Gini coefficient over time",
            columns=[
                OutputColumn(name=OUTPUT_COL_TIMESPAN, data_type="datetime"),
                OutputColumn(name=OUTPUT_COL_GINI, data_type="float"),
                OutputColumn(name=OUTPUT_COL_USERS, data_type="text"),
                OutputColumn(name=OUTPUT_COL_COUNT, data_type="integer"),
                OutputColumn(name=OUTPUT_COL_HASHTAGS, data_type="text"),
            ],
        )
    ],
)
