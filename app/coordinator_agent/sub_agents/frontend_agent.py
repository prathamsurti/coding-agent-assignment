from google.adk.agents.llm_agent import LlmAgent
from .._llm import _lite 
from ..prompts import frontend_prompt
from ...tools.file_ops import write_file,read_file,list_directory

root_agent = LlmAgent(
    name = "frontend_agent",
    model=_lite,
    instruction=frontend_prompt,
    tools=[write_file,read_file,list_directory]
)