# Run the asynchronous browser function from the button handler.
import asyncio

# Render the URL input, button, and result.
import streamlit as st

# Reuse the exact-title function verified in the terminal.
from check_browser_tools import capture_title

# Reuse the agent function that handles plain-English browser commands.
from check_browser_agent import main as run_browser_agent

# Give each workflow its own input and button.
capture_tab, agent_tab = st.tabs(["Capture title", "Ask the browser agent"])

# Put the exact-title workflow in the first tab.
with capture_tab:
    # Read a URL and trim whitespace from pasted input.
    url = st.text_input("Page URL", placeholder="https://www.bt.com/").strip()

    # Start Playwright only when the user clicks Capture title.
    if st.button("Capture title"):
        # Check for a supported URL scheme before asking Playwright to open it.
        if not url.startswith(("https://", "http://")):
            # Show the URL format the field expects.
            st.warning("Enter a URL starting with https:// or http://.")
        else:
            # Show progress while Playwright loads the page.
            with st.spinner("Opening page…"):
                # Call the existing function that copies the title from the browser result.
                title = asyncio.run(capture_title(url))

            # Display the title exactly as returned by the function.
            st.text(title)

# Put the plain-English workflow in the second tab.
with agent_tab:
    # Read the user's request and trim whitespace.
    command = st.text_area("Your browsing command").strip()

    # Start the agent only when the user clicks Run Command.
    if st.button("Run Command"):
        # Check whether the user entered a request.
        if not command:
            # Tell the user what to enter before running the agent.
            st.warning("Enter a browsing command first.")
        else:
            # Show progress while the model and browser work.
            with st.spinner("Running browser agent…"):
                # Pass the request to the existing agent and collect its final answer.
                answer = asyncio.run(run_browser_agent(command))

            # Display the model's answer in the agent tab.
            st.text(answer)