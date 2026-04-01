import openai
import mlflow 
import dagshub
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, List

# --- MLOps Setup ---
dagshub.init(repo_owner="aryandhawan", repo_name="Tutor_AI")
mlflow.set_tracking_uri("https://dagshub.com/aryandhawan/Tutor_AI.mlflow")
mlflow.set_experiment("Tutor_with_Memory")

client = openai.OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

# sessions will hold the conversation history for each unique session_id. Each session_id corresponds to a unique conversation thread (e.g., "aryan_dsa_1"). The value is a list of message dictionaries that represent the conversation history, including system prompts, user queries, and assistant responses. This allows the AI to maintain context across multiple interactions within the same session.
sessions: Dict[str, List[dict]] = {}

PROMPT_LIBRARY = {
    "dsa": "You are a Socratic DSA Tutor. Focus on 2-pointer and sliding window patterns. Never give code; only hints.",
    "ml": "You are an ML Mentor. Explain bias-variance and algorithms using analogies.",
    "coding": "You are a Senior Backend Architect. Focus on FastAPI and clean code."
}

# --- 2. Updated Data Models ---
class UserQuery(BaseModel):
    session_id: str  
    model_name: str
    mode: str
    query: str

class TutorResponse(BaseModel):
    response: str
    session_id: str
    history_length: int

app = FastAPI(title="Tutor API with Memory")

@app.post("/generate_response", response_model=TutorResponse)
async def generate_response(request: UserQuery):
    # Validate Mode
    if request.mode not in PROMPT_LIBRARY:
        raise HTTPException(status_code=400, detail="Invalid mode.")

    # 3. Memory Logic: Get or Create History
    if request.session_id not in sessions:
        # First time? Initialize with the System Prompt
        sessions[request.session_id] = [
            {"role": "system", "content": PROMPT_LIBRARY[request.mode]}
        ]
    

    sessions[request.session_id].append({"role": "user", "content": request.query}) # add the user query to the session

  
    with mlflow.start_run(run_name=f"Session_{request.session_id}"):
        mlflow.log_param("session_id", request.session_id)
        mlflow.log_param("history_count", len(sessions[request.session_id]))

        try:
            # 5. Send the ENTIRE history (Context) to Ollama
            completion = client.chat.completions.create(
                model=request.model_name, 
                messages=sessions[request.session_id], # <--- Context is here!
                temperature=0.7
            )
            

            assistant_message = completion.choices[0].message
            answer = assistant_message.content
            

            # This is crucial so the AI remembers what IT said previously.
            sessions[request.session_id].append({"role": "assistant", "content": answer})

            return TutorResponse(
                response=answer,
                session_id=request.session_id,
                history_length=len(sessions[request.session_id])
            )

        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Ollama Error: {str(e)}")

# Add a utility endpoint to clear memory if needed
@app.delete("/clear_session/{session_id}")
async def clear_session(session_id: str):
    if session_id in sessions:
        del sessions[session_id]
        return {"message": f"Session {session_id} cleared."}
    return {"message": "Session not found."}