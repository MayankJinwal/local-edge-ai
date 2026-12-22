import requests
from datetime import datetime, timezone



class LocalEngine:
    def __init__(self, model: str = "qwen2.5:1.5b", base_url: str = "http://localhost:11434/api/chat"):
        self.model = model
        self.base_url = base_url
    def chat(self, messages: list[dict]) -> str:
        now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        system_msg = {"role": "system", "content": f"Current UTC time: {now}. You are a concise, accurate CLI assistant. When Live Web Search Results are provided, answer strictly using ONLY those facts. Do not invent names or places."}
        payload = {"model":self.model,"messages": [system_msg] + messages,"stream":False}
       
        

        try:
            response = requests.post(self.base_url,json = payload,timeout=120)
            response.raise_for_status()
            data = response.json()
            return data.get("message", {}).get("content", "").strip()
        
        except requests.exceptions.RequestException as e:
            return f"[Engine Error]: {e}"



