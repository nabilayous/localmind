import requests

r = requests.post("http://localhost:11434/api/generate", json={
    "model": "qwen3:4b",
    "prompt": "Explain what a CPU does in one sentence.",
    "stream": False,
})
data = r.json()
print(data["response"])
tokens = data["eval_count"]
secs = data["eval_duration"] / 1e9
print(f"{tokens} tokens, {tokens/secs:.1f} tokens/s")