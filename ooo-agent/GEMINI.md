# OOO Agent

This directory contains the implementation of the "Out of Office" (OOO) agent.

The agent is designed to act as a personal assistant that intelligently handles incoming requests when a user is unavailable.

## How it Works

The main agent is defined in `agent.py`. Its behavior is guided by the instructions in `prompt.py`. The agent follows these steps:

1.  **Check Calendar**: It first uses the `is_out_of_office` tool (`tools/calendar.py`) to determine if the user is currently out of office by checking their calendar.

2.  **Respond Accordingly**:
    *   If the user is **not** OOO, it responds with a simple "thinking..." emoji.
    *   If the user **is** OOO, it crafts a humorous and helpful response.

3.  **Provide Assistance**: When OOO, the agent tries to resolve the request:
    *   **Technical Questions**: For technical inquiries, it uses a specialized `docs_agent_tool` (`tools/cloud_docs.py`) to search the official Google Cloud documentation and provide a summarized answer.
    *   **Finding an Expert**: For other requests, it uses the `substitute_finder_tool` (`tools/substitute.py`) to find a relevant coworker based on their experience in past projects.

## Components

- **`agent.py`**: Defines the main `ooo_agent` which orchestrates the tools.
- **`prompt.py`**: Contains the core prompt that defines the agent's personality and logic flow.
- **`tools/`**: A package containing the three main capabilities of the agent:
    - `calendar.py`: Checks for OOO events.
    - `cloud_docs.py`: An agent for searching Google Cloud documentation.
    - `substitute.py`: An agent for finding an expert substitute.
