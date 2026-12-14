"""ACPI AML Compliance Tests"""

from importlib.resources import read_binary

import pytest

from . import tables
from .interpreter import AMLInterpreter


def read_table(path: str) -> bytes:
    """Read a ACPI table file"""
    return read_binary(tables, path)


class AMLTests:
    """ACPI AML Compliance Tests"""

    @pytest.mark.parameterize(
        "interpreter",
        [
            pytest.param((32, lambda: read_table("object_type/ssdt.aml")), id="32 bit"),
            pytest.param((64, lambda: read_table("object_type/ssdt.aml")), id="64 bit"),
        ],
        indirect=True,
    )
    @pytest.mark.parameterize(
        "object_type,path",
        [
            # Target object accessed directly
            pytest.param(0, "\\_SB.TEST.TD00", id="unintialized"),
            pytest.param(1, "\\_SB.TEST.TD01", id="integer"),
            pytest.param(2, "\\_SB.TEST.TD02", id="string"),
            pytest.param(3, "\\_SB.TEST.TD03", id="buffer"),
            pytest.param(4, "\\_SB.TEST.TD04", id="package"),
            pytest.param(5, "\\_SB.TEST.TD05", id="field unit"),
            pytest.param(6, "\\_SB.TEST.TD06", id="device"),
            pytest.param(7, "\\_SB.TEST.TD07", id="event"),
            pytest.param(8, "\\_SB.TEST.TD08", id="method"),
            pytest.param(9, "\\_SB.TEST.TD09", id="mutex"),
            pytest.param(10, "\\_SB.TEST.TD0A", id="operation region"),
            pytest.param(11, "\\_SB.TEST.TD0B", id="power resource"),
            pytest.param(13, "\\_SB.TEST.TD0D", id="thermal zone"),
            pytest.param(14, "\\_SB.TEST.TD0E", id="buffer field"),
            pytest.param(16, "\\_SB.TEST.TD10", id="debug object"),
            pytest.param(0, "\\_SB.TEST.TD11", id="scope"),
            # Target object accessed thru a reference
            pytest.param(0, "\\_SB.TEST.TR00", id="referenced unintialized"),
            pytest.param(1, "\\_SB.TEST.TR01", id="referenced integer"),
            pytest.param(2, "\\_SB.TEST.TR02", id="referenced string"),
            pytest.param(3, "\\_SB.TEST.TR03", id="referenced buffer"),
            pytest.param(4, "\\_SB.TEST.TR04", id="referenced package"),
            pytest.param(5, "\\_SB.TEST.TR05", id="referenced field unit"),
            pytest.param(6, "\\_SB.TEST.TR06", id="referenced device"),
            pytest.param(7, "\\_SB.TEST.TR07", id="referenced event"),
            pytest.param(8, "\\_SB.TEST.TR08", id="referenced method"),
            pytest.param(9, "\\_SB.TEST.TR09", id="referenced mutex"),
            pytest.param(10, "\\_SB.TEST.TR0A", id="referenced operation region"),
            pytest.param(11, "\\_SB.TEST.TR0B", id="referenced power resource"),
            pytest.param(13, "\\_SB.TEST.TR0D", id="referenced thermal zone"),
            pytest.param(14, "\\_SB.TEST.TR0E", id="referenced buffer field"),
            pytest.param(16, "\\_SB.TEST.TR10", id="referenced debug object"),
            pytest.param(0, "\\_SB.TEST.TR11", id="referenced scope"),
        ],
    )
    def test_object_type(self, interpreter: AMLInterpreter, object_type: int, path: str) -> None:
        """Test implementation of the ObjectType() ASL operator"""
        result = interpreter.evaluate_object(path)

        assert isinstance(result, int)
        assert result == object_type
