from google.adk.agents.llm_agent import Agent
from .sub_agents.backend_agent import root_agent
from pathlib import Path
import sys 
import os 


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ._llm import _lite
from .prompts import coordinator_agent

from .sub_agents.backend_agent import root_agent as backend_agent 
from .sub_agents.frontend_agent import root_agent as frontend_agent 




root_agent = Agent(
    model=_lite,
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction=coordinator_agent,
    sub_agents=[frontend_agent,backend_agent]
)
