"""MasterBot External Coder package.

v0.2.0 – scaffold + secrets + memory subsystems.
Runtime agent loop is still forthcoming.
"""

from . import memory, secrets, core

__version__ = "0.2.0"

__all__ = ["memory", "secrets", "core", "__version__"]
