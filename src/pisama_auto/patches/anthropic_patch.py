"""Anthropic SDK auto-instrumentation patch -- compatibility shim.

The real implementation lives in ``pisama.auto.patches.anthropic_patch``.
This module *is* that module at runtime (same ``sys.modules`` swap as
``pisama_auto/_tracer.py`` -- see that module's docstring for the full
rationale).
"""

import logging
import sys

from pisama.auto.patches import anthropic_patch as _real_anthropic_patch
from pisama.auto.patches.anthropic_patch import *  # noqa: F401,F403

# See pisama_auto/__init__.py's module docstring (`logger` bullet): rebind
# this module's own `logger` name -- not the shared "pisama.auto"-registered
# object -- to `logging.getLogger("pisama_auto")`.
_real_anthropic_patch.logger = logging.getLogger("pisama_auto")

sys.modules[__name__] = _real_anthropic_patch
