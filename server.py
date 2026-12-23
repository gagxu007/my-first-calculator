"""Expose calculator functions through the MCP Python SDK v2."""
from mcp.server import MCPServer
import calculator

mcp = MCPServer("My Calculator")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return calculator.add(a, b)


@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a."""
    return calculator.subtract(a, b)


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return calculator.multiply(a, b)


@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide a by b. b must not be zero."""
    return calculator.divide(a, b)


@mcp.tool()
def percentage(value: float, percent: float) -> float:
    """Calculate percent percent of value, e.g. 15 percent of 200 is 30."""
    return calculator.percentage(value, percent)


if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="127.0.0.1", port=8000)
