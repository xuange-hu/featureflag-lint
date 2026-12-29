"""featureflag-lint — feature flag config auditor."""
__version__ = "0.1.0"

from featureflag_lint.model import ConfigError, Flag, FlagConfig, load
from featureflag_lint.rules import RULES, check_config
from featureflag_lint.engine import Report, exit_code, scan_file, scan_paths, summary_line

__all__ = [
    "ConfigError", "Flag", "FlagConfig", "load",
    "RULES", "check_config",
    "Report", "exit_code", "scan_file", "scan_paths", "summary_line",
]
