"""Secrets management for MasterBot External Coder.

Never log, print, or commit real secret values.
"""

from .loader import load_secrets, get_secret, SecretsError

__all__ = ["load_secrets", "get_secret", "SecretsError"]
