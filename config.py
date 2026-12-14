"""League-owned configuration for a thin Pitch Oracle consumer."""

from dataclasses import replace

from pitch_oracle_core import ThemeConfig, get_league_config


LEAGUE_CONFIG = replace(
    get_league_config("eredivisie"),
    theme=ThemeConfig(
        primary="#c8102e",
        primary_dark="#8c0b20",
        sidebar="#f8eff0",
        page="#ffffff",
        border="#e9d9da",
        muted="#64748b",
    ),
)
