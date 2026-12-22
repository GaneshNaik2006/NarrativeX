import os 
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY=os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL=os.getenv("OPENROUTER_MODEL")





if not OPENROUTER_API_KEY :
    raise ValueError("Open router Api Key is Missing")
if not OPENROUTER_MODEL:
    raise ValueError("OpenRouter model is Missing")

