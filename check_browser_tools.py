# Run the asynchronous MCP startup and tool-discovery calls.
import asyncio

# Import the framework class that manages the application lifecycle.
from mcp_agent.app import MCPApp

# Import the agent class that selects which server to use.
from mcp_agent.agents.agent import Agent


# Group the async setup and tool discovery into one function.
async def capture_title(url: str) -> str:
    # Create the application that reads our MCP configuration.
    app = MCPApp(name="browser_tool_check")

    # Start the app and let it clean up when the block exits.
    async with app.run():
        # Connect this agent to the server named in the YAML file.
        async with Agent(name="browser_tool_check", server_names=["playwright"]) as agent:
            # Request the tool definitions advertised by Playwright MCP.
            result = await agent.call_tool(
                # Use the exact tool name returned by our discovery test.
                name="playwright_browser_navigate",
                # Send the URL using the argument defined by the tool.
                arguments={"url": url},
            )

            # Print the browser's response so we can inspect it.
                        # Combine the text blocks returned by the browser tool.
            browser_text = "\n".join(
                item.text for item in result.content if item.type == "text"
            )

            # Find the first line that starts with Playwright's title label.
            title_line = next(
                (line for line in browser_text.splitlines() if line.startswith("- Page Title:")),
                "",
            )

            # Remove the label and surrounding whitespace, keeping the title itself.
            title = title_line.removeprefix("- Page Title:").strip()

            # Return the exact title so the caller can decide how to display it.
            return title or "Could not capture the page title."


# Run the known BT test when this file is launched directly.
if __name__ == "__main__":
    # Print the title returned by the same function Streamlit will use.
    print(asyncio.run(capture_title("https://www.bt.com/")))