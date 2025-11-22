from google.adk.agents.llm_agent import LlmAgent
from .._llm import _lite 
from ..prompts import backend_prompt
from ...tools.file_ops import write_file,read_file,list_directory


root_agent = LlmAgent(
    name = "backend_agent", 
    model=_lite,
    instruction=backend_prompt,
    tools=[write_file,read_file,list_directory]
)