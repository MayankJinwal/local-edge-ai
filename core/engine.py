import requests

class LocalEngine:
    def __init__(self, model: str = "qwen2.5:1.5b", base_url: str = "http://localhost:11434/api/generate"):
        self.model = model
        self.base_url = base_url
    def generate(self, prompt: str) -> str:
        payload = {"model":self.model,"prompt":prompt,"stream":False}

        try:
            response = requests.post(self.base_url,json = payload,timeout=30)
            response.raise_for_status()
            data = response.json()
            return data.get("response", "").strip()
        
        except requests.exceptions.RequestException as e:
            return f"[Engine Error]: {e}"



