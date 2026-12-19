"""Exercise a real stdio server. Install this project first or pass its launch command."""
import asyncio
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def check(session):
    await session.initialize()
    tools = (await session.list_tools()).tools
    assert all(t.annotations.readOnlyHint for t in tools)
    assert {t.name for t in tools} == {"bazi", "liuyao", "meihua", "guanxiang_guide"}

    async def data(name, **params):
        reply = await session.call_tool(name, params)
        assert not reply.isError, reply.content
        return reply.structuredContent

    result = await data("meihua", numbers=[12, 25, 9])
    assert result["data"]["changed"]["number"] == 54
    assert (await data("liuyao", lines=[9] * 6))["data"]["changed"]["number"] == 2
    params = dict(birth_city="北京", calendar="solar", utc_offset="+08:00",
                  time_basis="civil_standard", dst_minutes=0)
    known = await data("bazi", birth="2005-12-23T08:37:00", time_precision="minute", **params)
    assert known["data"]["pillars"]["hour"]["ganzhi"] == "壬辰"
    day = await data("bazi", birth="2024-02-04", time_precision="unknown", **params)
    assert len(day["data"]["candidates"]) == 2 and "hour" not in day["data"]["pillars"]
    assert (await session.call_tool("meihua", {"numbers": [True, 2, 3]})).isError
    guide = "guanxiang_guide"
    assert (await session.call_tool(guide, {"topic": "../README"})).isError
    instructions = await session.call_tool(guide, {"topic": "skill"})
    assert not instructions.isError and "guanxiang-divination" in instructions.content[0].text
    print("OK", ", ".join(t.name for t in tools))


async def main():
    command = sys.argv[1:] or [sys.executable, "-m", "guanxiang_divination.scripts.mcp_server"]
    server = StdioServerParameters(command=command[0], args=command[1:])
    async with stdio_client(server) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await check(session)


if __name__ == "__main__":
    asyncio.run(main())
