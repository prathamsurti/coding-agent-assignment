from google.adk.models.lite_llm import LiteLlm 
import os 

BASE_URL="http://localhost:11434/v1"
MODEL_NAME = "llama3.1"

_lite= LiteLlm(
    model=f"ollama/{MODEL_NAME}",
    api_base = BASE_URL,
    temperature= 0.0
)