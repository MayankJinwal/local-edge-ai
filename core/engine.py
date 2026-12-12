import requests

class LocalEngine:
    def __init__(self, model: str = "qwen2.5:1.5b", base_url: str = "http://localhost:11434/api/chat"):
        self.model = model
        self.base_url = base_url
    def chat(self, messages: list[dict]) -> str:
        payload = {"model":self.model,"messages": messages,"stream":False}

        try:
            response = requests.post(self.base_url,json = payload,timeout=120)
            response.raise_for_status()
            data = response.json()
            return data.get("message", {}).get("content", "").strip()
        
        except requests.exceptions.RequestException as e:
            return f"[Engine Error]: {e}"



