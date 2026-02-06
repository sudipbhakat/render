import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = FastAPI(title="LLM Chat Backend")

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class ChatRequest(BaseModel):
    message: str
    history: list = []

class ChatResponse(BaseModel):
    response: str

@app.get("/")
async def root():
    return {"message": "Chatbot Backend is running"}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        # Prepare messages including history
        messages = [{"role": "system", "content": "You are a helpful and friendly AI assistant."}]
        
        # Add history
        for msg in request.history:
            messages.append(msg)
            
        # Add current user message
        messages.append({"role": "user", "content": request.message})

        # Call OpenAI API
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo", # Or gpt-4o if available
            messages=messages
        )

        ai_response = completion.choices[0].message.content
        return ChatResponse(response=ai_response)

    except Exception as e:
        print(f"Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
