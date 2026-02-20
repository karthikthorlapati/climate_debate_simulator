import httpx
import json
import os
from core.rag_service import RAGService

class Debater:
    def __init__(self, country: str):
        self.country = country
        self.rag = RAGService()
        # In Docker Compose, the service name is 'ollama'
        self.url = "http://ollama:11434/api/chat"

    async def speak(self, topic: str, history: str):
        print(f"--- {self.country} is starting to think... ---")
        
        context = self.rag.get_policy_context(self.country)
        
        prompt = f"""
        You are the official representative for {self.country}.
        Topic: {topic}
        Policy Guidelines: {context}
        Debate History: {history}

        Task: Provide a 1-paragraph argument. 
        End with: STANCE: [supportive/opposed/neutral]
        """

        payload = {
            "model": "llama3:8b",
            "messages": [{"role": "user", "content": prompt}],
            "stream": False
        }

        # timeout=None tells the app to wait as long as the local LLM needs
        async with httpx.AsyncClient(timeout=None) as client:
            try:
                response = await client.post(self.url, json=payload)
                if response.status_code != 200:
                    raise Exception(f"Ollama Error: {response.text}")
                
                result = response.json()
                content = result['message']['content']
                
                print(f"--- {self.country} has finished speaking. ---")
                return content
                
            except Exception as e:
                print(f"!!! Error during {self.country}'s turn: {str(e)} !!!")
                raise e