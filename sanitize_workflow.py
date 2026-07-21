import json
from pathlib import Path

path = Path(r"e:\n8n_Project\AI Document Processor\AI Document Processor.json")

with path.open("r", encoding="utf-8") as f:
    data = json.load(f)

secret_keys = {"credentials", "apiKey", "api_key", "accessToken", "token", "secret", "password", "authorization"}


def sanitize(obj):
    if isinstance(obj, dict):
        for key in list(obj.keys()):
            if key.lower() in secret_keys or "credential" in key.lower() or "api" in key.lower() and key.lower() in {"apikey", "api_key", "api"}:
                del obj[key]
            else:
                sanitize(obj[key])
    elif isinstance(obj, list):
        for item in obj:
            sanitize(item)

sanitize(data)
path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Sanitized {path}")
