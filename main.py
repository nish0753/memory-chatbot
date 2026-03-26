from fastapi import FastAPI
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# 1. Load keys and setup the AI & Memory
load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7,
)

# 2. Our custom memory — a simple list of messages that grows over time!
chat_history = [
    SystemMessage(content="You are a helpful and friendly AI assistant.")
]

# 3. Setup FastAPI App
app = FastAPI(title="AI Chat with Memory")

# 4. Create a model for what the user will send us
class ChatRequest(BaseModel):
    message: str

# 5. Create the /chat Endpoint
@app.post("/chat")
def chat_endpoint(request: ChatRequest):
    # Add the user's new message to our history
    chat_history.append(HumanMessage(content=request.message))
    
    # Send the ENTIRE history (all past messages) to the AI
    ai_response = llm.invoke(chat_history)
    
    # Save the AI's response to our history too
    chat_history.append(AIMessage(content=ai_response.content))
    
    # Return the response as JSON
    return {"reply": ai_response.content}
