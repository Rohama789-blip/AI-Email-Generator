import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from google import genai

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

app = FastAPI(title="AI Email Generator")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"email": None},
    )


@app.post("/generate", response_class=HTMLResponse)
async def generate_email(
    request: Request,
    recipient_name: str = Form(...),
    email_purpose: str = Form(...),
    tone: str = Form(...),
):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        email = "Deployment is ready, but the Gemini API key is not configured yet. Add GEMINI_API_KEY in your Vercel project environment variables, then redeploy."
    else:
        prompt = f"""
You are a professional email writing assistant.
Create a complete, ready-to-send email using the information below.

Recipient Name: {recipient_name}
Email Purpose: {email_purpose}
Tone: {tone}

Requirements:
- Include a suitable subject line.
- Include a proper greeting and professional closing.
- Keep the email clear, polished, and specific to the purpose.
- Follow the requested tone.
- Do not add explanations outside the email.
"""
        try:
            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(
                model="gemini-3.6-flash",
                contents=prompt,
            )
            email = response.text or "The AI model returned an empty response. Please try again."
        except Exception:
            email = "Email generation failed. Please check that your Gemini API key is valid and that the selected model is available, then try again."

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"email": email},
    )
