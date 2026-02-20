from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from datetime import datetime
import traceback
from agents.debater import Debater

app = FastAPI()

class DebateRequest(BaseModel):
    topic: str
    rounds: int = 1

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/debate/start")
async def start_debate(request: DebateRequest):
    try:
        print(f"LOG: Debate started on topic: {request.topic}")
        agents = [Debater("USA"), Debater("EU"), Debater("China")]
        transcript = []
        history_text = ""

        for r in range(1, request.rounds + 1):
            for agent in agents:
                # This calls the speak function we updated above
                message_content = await agent.speak(request.topic, history_text)
                
                content_lower = message_content.lower()
                stance = "neutral"
                if "supportive" in content_lower: stance = "supportive"
                elif "opposed" in content_lower: stance = "opposed"

                entry = {
                    "round": r,
                    "agent": agent.country,
                    "message": message_content,
                    "stance": stance,
                    "timestamp": datetime.utcnow().isoformat()
                }
                transcript.append(entry)
                history_text += f"\n{agent.country}: {message_content}"

        print("LOG: Debate completed successfully.")
        return {"messages": transcript}
    
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

# Ensure this is at the bottom
app.mount("/", StaticFiles(directory="static", html=True), name="static")