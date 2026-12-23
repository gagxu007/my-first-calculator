"""Connect to the running calculator server and exercise its tools."""
import asyncio
from mcp import Client


async def main():
    async with Client("http://127.0.0.1:8000/mcp") as client:
        result = await client.list_tools()
        print("Available tools:", ", ".join(tool.name for tool in result.tools))

        examples = [
            ("add", {"a": 10, "b": 5}, 15),
            ("subtract", {"a": 10, "b": 5}, 5),
            ("multiply", {"a": 10, "b": 5}, 50),
            ("divide", {"a": 10, "b": 5}, 2),
            ("percentage", {"value": 200, "percent": 15}, 30),
        ]
        for name, arguments, expected in examples:
            result = await client.call_tool(name, arguments)
            assert not result.is_error, f"{name}: {result.content}"
            actual = result.structured_content["result"]
            assert actual == expected, f"{name}: {actual} != {expected}"
            print(f"{name}: {actual}")

        result = await client.call_tool("divide", {"a": 10, "b": 0})
        assert result.is_error, "Division by zero should return an error."
        print("Division-by-zero protection: passed")
        print("All six tests passed.")


if __name__ == "__main__":
    asyncio.run(main())
