"""Optional MCP adapter. Keep calculations in the dependency-free CLI module."""
from pathlib import Path
from typing import Annotated, Any, Literal

from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from pydantic import Field, StrictInt

from .divination import calculate

server = FastMCP(
    "guanxiang-divination",
    instructions="先核对历法、时区、精度与夏令时。工具只计算传统符号，区分输入事实、计算、文化解释和现实建议。",
    log_level="WARNING",
)
READ_ONLY = ToolAnnotations(readOnlyHint=True, openWorldHint=False)
ROOT = Path(__file__).resolve().parents[1]


@server.tool(annotations=READ_ONLY)
def bazi(
    birth: str,
    time_precision: Literal["minute", "second", "unknown"],
    birth_city: str,
    calendar: Literal["solar"],
    time_basis: Literal["civil_standard"],
    utc_offset: Literal["+08:00"],
    dst_minutes: Literal[0, 60],
    sect: Literal[1, 2] = 2,
    gender_convention: Literal["male", "female"] | None = None,
) -> dict[str, Any]:
    """八字 BaZi, 1901–2099. Use verified Gregorian local clock YYYY-MM-DDTHH:MM:SS.
    For unknown hour pass YYYY-MM-DD only. Verify the fixed standard offset and
    DST for the whole input interval. Never guess the hour or gender convention.
    Only request luck cycles when the user opts in and the birth time is known.
    """
    return calculate({
        "method": "bazi", "birth": birth, "time_precision": time_precision,
        "birth_city": birth_city, "calendar": calendar, "time_basis": time_basis,
        "utc_offset": utc_offset, "dst_minutes": dst_minutes, "sect": sect,
        "gender_convention": gender_convention,
    })


@server.tool(annotations=READ_ONLY)
def liuyao(
    lines: Annotated[list[Literal[6, 7, 8, 9]], Field(min_length=6, max_length=6)],
) -> dict[str, Any]:
    """六爻 I Ching. Six recorded casts, bottom to top. Hexagrams only, no 纳甲."""
    return calculate({"method": "liuyao", "lines": lines})


@server.tool(annotations=READ_ONLY)
def meihua(
    numbers: Annotated[
        list[Annotated[StrictInt, Field(ge=1, le=10**12)]], Field(min_length=3, max_length=3)
    ],
) -> dict[str, Any]:
    """梅花易数 Meihua. Use three positive integers for upper, lower and moving line."""
    return calculate({"method": "meihua", "numbers": numbers})


@server.tool(annotations=READ_ONLY)
def guanxiang_guide(topic: Literal["skill", "input-contract", "methods", "sources"] = "skill") -> str:
    """Read the bundled interpretation rules, input conventions, methods or bibliography."""
    path = ROOT / "SKILL.md" if topic == "skill" else ROOT / "references" / f"{topic}.md"
    return path.read_text(encoding="utf-8")


def main():
    server.run(transport="stdio")


if __name__ == "__main__":
    main()
