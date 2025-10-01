# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""OOO Agent that helps your coworkers find an answer in your absence."""

from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool

from . import prompt
from .tools import is_out_of_office, docs_agent_tool, substitute_finder_tool

MODEL = "gemini-2.5-flash"

root_agent = LlmAgent(
    name="ooo_agent",
    model=MODEL,
    description=(
        "OOO Agent that responds to messages in our absence."
        "OOO Agent helps your coworkers find an answer in your absence."
    ),
    instruction=prompt.OOO_AGENT_PROMPT,
    tools=[
        is_out_of_office,
        docs_agent_tool,
        substitute_finder_tool
    ],
)