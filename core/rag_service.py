import json
import os

class RAGService:
    def get_policy_context(self, country_code: str):
        # Inside Docker, your files are in /app/data/policies/
        filename = f"{country_code.lower()}_policy.json"
        path = os.path.join("/app", "data", "policies", filename)
        
        if not os.path.exists(path):
            print(f"DEBUG: File not found at {path}")
            return "No policy data found. Speak generally about the country's interests."
        
        with open(path, "r") as f:
            data = json.load(f)
            return f"Positions: {data.get('key_positions', [])}. Red Lines: {data.get('red_lines', [])}"