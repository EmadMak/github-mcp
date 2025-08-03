from fastmcp import Client, FastMCP
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import asyncio
from google import genai

class PromptPayload(BaseModel):
    prompt: str

app = FastAPI()
client = Client("http://0.0.0.0:9000/mcp/")
gemini_client = genai.Client()

@app.on_event("startup")
async def startup_event():
    await client.__aenter__()

@app.on_event("shutdown")
async def shutdown_event():
    await client.__aexit__()

@app.post("/ask")
async def ask(payload: PromptPayload):
    try:
        response = await gemini_client.aio.models.generate_content(
                model="gemini-2.5-flash",
                contents=payload.prompt,
                config=genai.types.GenerateContentConfig(
                    temperature=0,
                    tools=[client.session],
                    ),
                )
        return {"response": response.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

