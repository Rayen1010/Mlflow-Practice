from openai import OpenAI
client = OpenAI(
    base_url="http://localhost:11434/v1",  # my local ollama instead of OpenAI's servers
    api_key="ollama",  # required by the library but ignored
)

