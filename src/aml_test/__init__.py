"""Test Suite for ACPI AML interpreters"""

from ._version import version as __version__  # noqa: F401
from .interpreter import ACPIData, AMLInterpreter, FatalACPIError
from .tests import AMLTests

__author__ = "Armin Wolf"
__email__ = "armin.wolf@mailbox.tu-dresden.de"
__all__ = ("ACPIData", "AMLInterpreter", "AMLTests", "FatalACPIError")
