from modelcontextprotocol.server import Server
from modelcontextprotocol.server.stdio import StdioServerTransport

from tools import (
    match_regex,
    replace_regex,
    validate_regex,
    MatchInput,
    ReplaceInput,
    ValidateInput,
)

server = Server(
    name="regex-mcp-server",
    version="1.0.0",
)

server.add_tool(
    name="match_regex",
    description="Find regex matches in a string",
    input_model=MatchInput,
    handler=match_regex,
)

server.add_tool(
    name="replace_regex",
    description="Replace regex matches in a string",
    input_model=ReplaceInput,
    handler=replace_regex,
)

server.add_tool(
    name="validate_regex",
    description="Check if regex is valid",
    input_model=ValidateInput,
    handler=validate_regex,
)


if __name__ == "__main__":
    transport = StdioServerTransport()
    server.connect(transport)
