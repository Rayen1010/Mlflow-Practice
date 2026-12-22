# MLflow Tracing with a local LLM (Ollama)

## The code

```python
from import_llm_client import client                 # 0
import mlflow                                        # 1
mlflow.set_tracking_uri("http://127.0.0.1:5000")     # 2
mlflow.set_experiment("genai-ollama")                # 3
mlflow.openai.autolog()                              # 4

response = client.chat.completions.create(           # 5
    model="llama3.2",
    messages=[{"role": "user", "content": "Explain MLflow in one sentence."}],
)
print(response.choices[0].message.content)           # 6
```

## Key word: trace

A **trace** is the record MLflow keeps of one LLM call: what went in, what came out,
how long it took, and how many tokens it used. One call = one trace.

Example: the trace for the call above looks roughly like this:

| Field    | Example value                                                     |
|----------|-------------------------------------------------------------------|
| Input    | `[{"role": "user", "content": "Explain MLflow in one sentence."}]` |
| Output   | `"MLflow is an open-source platform for managing the ML lifecycle..."` |
| Model    | `llama3.2`                                                        |
| Duration | `2.3 s`                                                           |
| Tokens   | input: 33, output: 21, total: 54                                  |
| Status   | `OK`                                                              |

Traces are sent to the MLflow server, saved in `mlflow.db`, and shown in the UI.
Without tracing, all of this is lost as soon as the script ends.

## The order: set up tracing first (lines 1-4), then call the model (lines 5-6)

If tracing is switched on *after* the call, that call is not recorded.

---

### Line 0: `from import_llm_client import client`
Brings in the client (the "waiter") created in `import_llm_client.py`.
It must exist before line 5 uses it.

### Line 1: `import mlflow`
Loads the MLflow library. Nothing happens yet: it's just the toolbox.

### Line 2: `mlflow.set_tracking_uri("http://127.0.0.1:5000")`
Tells MLflow **where to send the traces**: the MLflow server started with
`uv run mlflow server`.

- `127.0.0.1` = `localhost` = this computer
- `5000` = the port the MLflow server listens on

Same idea as `base_url`: an address of a server. There are now **two servers**:

| Server | Address           | Role                               |
|--------|-------------------|------------------------------------|
| Ollama | `localhost:11434` | generates the answers (the kitchen) |
| MLflow | `127.0.0.1:5000`  | stores the traces (the archive)     |

Comes before line 3 because line 3 talks to the server.
Without it, MLflow saves locally and the UI won't show the traces.

### Line 3: `mlflow.set_experiment("genai-ollama")`
Chooses the **experiment** (a named folder) the traces go into.
Created if it doesn't exist, reused if it does.
Without it, traces go to the "Default" experiment and get mixed with other work.

### Line 4: `mlflow.openai.autolog()`
Switches on **automatic tracing** for the `openai` library.

What really happens: MLflow wraps the library's `create` method, so every call
goes through MLflow first:

```
your call ──▶ MLflow starts a timer and records the input
           ──▶ the real create() sends the request to Ollama
           ◀── Ollama's answer comes back
           ◀── MLflow records output, duration and tokens, sends the trace to the server
your code gets the response, as if MLflow weren't there
```

MLflow watches the **client** (the `openai` library), not the server,
so it works whether the client points to OpenAI or to Ollama.

Must come before line 5: calls made before it are not traced.

### Line 5: the call to the model
```python
response = client.chat.completions.create(
    model="llama3.2",
    messages=[{"role": "user", "content": "Explain MLflow in one sentence."}],
)
```
The request is actually sent here, to `http://localhost:11434/v1/chat/completions`.

- `chat.completions.create`: "create an answer for a chat". Mirrors the endpoint `/chat/completions`.
- `model="llama3.2"`: which model. Must match a name from `ollama list`.
- `messages=[...]`: the conversation, as a **list** of messages.
  Each message has a `role` (who speaks) and `content` (what they say):
  - `"system"`: instructions for the model (e.g. "answer like a teacher")
  - `"user"`: me
  - `"assistant"`: the model's previous replies

The model has **no memory** between calls: to continue a chat, send the whole
history in `messages` every time. That's why it's a list.

### Line 6: `print(response.choices[0].message.content)`
The answer comes back as nested objects. Open them layer by layer:

```
response                      ← the whole reply (also has model name, token usage...)
 └── .choices                 ← a LIST of possible answers
      └── [0]                 ← the first (usually only) one
           └── .message       ← the model's message: {role: "assistant", content: ...}
                └── .content  ← the text ✅
```

---

## What happens when the script runs

1. MLflow learns the server address and selects or creates the experiment.
2. MLflow wraps the `openai` library (tracing is on).
3. The call goes through MLflow's wrapper, which starts the trace.
4. The client sends an HTTP request to **Ollama** (port 11434).
5. llama3.2 generates the text, and Ollama sends it back.
6. MLflow sends the **trace** to the **MLflow server** (port 5000), which saves it in `mlflow.db`.
7. The text is printed.
8. In the UI: **genai-ollama → Traces** to see it.

## Before running

Both servers must be on:
- Ollama: runs in the background (check: `curl.exe http://localhost:11434`)
- MLflow: `uv run mlflow server` in **another terminal**, kept open

## To remember

> **Address, folder, start tracing, then call and read.**
> `set_tracking_uri` → `set_experiment` → `autolog` → `create` → `print`
