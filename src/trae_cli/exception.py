from __future__ import annotations


class TraeCLIException(Exception):
    """Base exception class for Kimi CLI."""

    pass


class ConfigError(TraeCLIException):
    """Configuration error."""

    pass


class AgentSpecError(TraeCLIException):
    """Agent specification error."""

    pass
