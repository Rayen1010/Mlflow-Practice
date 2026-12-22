from import_llm_client import client                 # 0
import mlflow                                        # 1
mlflow.set_tracking_uri("http://127.0.0.1:5000")     # 2
mlflow.set_experiment("genai-ollama")                # 3
mlflow.openai.autolog()                              # 4

response = client.chat.completions.create(           # 5
    model="llama3.2",
    messages=[{"role": "system", "content": "you are a helpful weather assistant."},
              {"role": "user", "content": "What is the weather like today in Ariana soghra, ariana, tunisia, ?"},],
)
print(response.choices[0].message.content)           # 6