"""Abstract Interface for the AML Interpreter"""

from abc import ABC, abstractmethod
from collections.abc import Sequence
from typing import override

type ACPIData = int | str | bytes | Sequence[ACPIData]


class FatalACPIError(RuntimeError):
    """Raised by the AML interpreter if the Fatal() ASL opcode is executed"""

    error_type: int

    error_code: int

    argument: int

    def __init__(self, error_type: int, error_code: int, argument: int) -> None:
        super().__init__("Fatal ACPI Error")
        self.error_type = error_type
        self.error_code = error_code
        self.argument = argument

    @override
    def __repr__(self):
        return f"FatalACPIError({self.error_type}, {self.error_code}, {self.argument})"

    @override
    def __str__(self):
        return f"(type: {self.error_type}, code: {self.error_code}, argument: {self.argument})"


class AMLInterpreter(ABC):
    """Interpreter for executing AML code"""

    @abstractmethod
    def evaluate_object(self, path: str, parameters: Sequence[ACPIData] | None = None) -> ACPIData:
        """Evaluate a ACPI Namespace object"""
