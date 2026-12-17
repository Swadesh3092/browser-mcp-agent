# Run the asynchronous MCP startup and tool-discovery calls.
import asyncio

# Import the framework class that manages the application lifecycle.
from mcp_agent.app import MCPApp

# Import the agent class that selects which server to use.
from mcp_agent.agents.agent import Agent

# Import the adapter that can send model requests to Ollama.
from mcp_agent.workflows.llm.augmented_llm_openai import OpenAIAugmentedLLM


# Group the async setup and tool discovery into one function.
async def main (message: str) -> str:
    # Create the application that reads our MCP configuration.
    app = MCPApp(name="browser_tool_check")

    # Start the app and let it clean up when the block exits.
    async with app.run():
        # Connect this agent to the server named in the YAML file.
                # Define the browser agent and select the Playwright server.
        async with Agent(
            # Give the agent a name that appears in the logs.
            name="browser_title_agent",
            # Tell the model how to get the title and handle a failed call.
            instruction=(
                "If navigation returns a final page title, reply with that title only. "
                "If the page is still loading, call browser_wait_for with time set "
                "to the JSON number 1, then call browser_snapshot. "
                "If you still cannot verify the title, say so. "
                "Return only the title or a brief failure message."
            ),
            # Give the agent the tools from the configured Playwright server.
            server_names=["playwright"],
            # Expose only the tools needed for the page-title test.
            tool_filter={
                "playwright": [
                    "browser_navigate",
                    "browser_wait_for",
                    "browser_snapshot",
                ]
            },
        ) as agent:
            # Connect the agent to the model configured in YAML.
            llm = await agent.attach_llm(OpenAIAugmentedLLM)

            return await llm.generate_str(message=message)


# Run the BT test only when this file is launched directly.
if __name__ == "__main__":
    # Send the original test request through the same function Streamlit will use.
    answer = asyncio.run(main("Open https://www.bt.com and tell me the page title."))

    # Print the answer for the terminal test.
    print(answer)