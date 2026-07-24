import os
import uuid
import pandas as pd
from typing import Optional, List, Dict

from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

# --- LangChain Imports ---
from langchain_core.messages import HumanMessage, AIMessage
from appointment_agent import compiled_app

# --- App Configuration ---
app = FastAPI(title="Dr. AI Premium Backend")

# Mount static files (CSS, JS)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Template engine (Jinja2)
templates = Jinja2Templates(directory="templates")

# In-memory session store
chat_sessions: Dict[str, List] = {}

# --- Pydantic Models ---
class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    session_id: str

# --- Routes ---

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """Serves the Premium UI."""
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(payload: ChatRequest):
    """
    Async chat endpoint that runs the LangGraph agent.
    """
    user_msg = payload.message
    session_id = payload.session_id or str(uuid.uuid4())

    # Initialize session if new
    if session_id not in chat_sessions:
        chat_sessions[session_id] = [
            AIMessage(content="Hello! I am **Dr. AI's assistant**.  \nTo begin, please tell me your **Name**, **Date**, and **Time**.")
        ]
    
    # Append User Message
    chat_sessions[session_id].append(HumanMessage(content=user_msg))

    try:
        # Run LangGraph (Synchronous generator wrapped in async endpoint)
        inputs = {"messages": chat_sessions[session_id]}
        response_text = "Thinking..."
        
        # Iterate through the graph steps
        for step in compiled_app.stream(inputs):
            if step.get('agent'):
                response_text = step['agent']['messages'][-1].content
            if step.get('execute_tool_and_end'):
                response_text = step['execute_tool_and_end']['messages'][-1].content
        
        # Update history
        chat_sessions[session_id].append(AIMessage(content=response_text))
        
        return ChatResponse(response=response_text, session_id=session_id)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/bookings")
async def get_bookings():
    """Returns list of bookings for the admin sidebar."""
    if os.path.exists('patient_bookings.csv'):
        try:
            df = pd.read_csv('patient_bookings.csv')
            df = df.fillna("") # Clean NaN for JSON
            return df.to_dict(orient='records')
        except Exception:
            return []
    return []

@app.get("/api/download")
async def download_file():
    """Downloads the CSV file."""
    file_path = 'patient_bookings.csv'
    if os.path.exists(file_path):
        return FileResponse(file_path, media_type='text/csv', filename="patient_bookings.csv")
    raise HTTPException(status_code=404, detail="No bookings found yet.")

