from fastapi import FastAPI
from pydantic import BaseModel
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

class UserPrompt(BaseModel):
    prompt: str

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

@app.post("/generate-dork")
async def generate_dork(user_prompt: UserPrompt):
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": "You are a google dork generator. You are given a prompt by a user and your task is to generate a google dork to find leads on linkedin. For instance: user: 'I'm working on web development and I'm looking for lead who wants to create their own websites' API: site:linkedin.com/in 'Web Development' 'Website' 'Founder'"
            },
            {
                "role": "user",
                "content": user_prompt.prompt,
            }
        ],
        model="llama3-8b-8192",
    )
    dork = chat_completion.choices[0].message.content
    return {"dork": dork}
