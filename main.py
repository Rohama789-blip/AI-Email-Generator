import os

from dotenv import load_dotenv
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from google import genai

# Load .env
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing. Check your .env file.")

# Gemini client
client = genai.Client(api_key=api_key)

# FastAPI application
app = FastAPI(title="AI Email Generator")

# Templates folder
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "email": None
        }
    )


@app.post("/generate", response_class=HTMLResponse)
async def generate_email(
    request: Request,
    recipient_name: str = Form(...),
    email_purpose: str = Form(...),
    tone: str = Form(...)
):

    prompt = f"""
You are a professional email writing assistant.

Create a complete email using the information below.

Recipient Name:
{recipient_name}

Email Purpose:
{email_purpose}

Tone:
{tone}

Requirements:
- Include a suitable subject line.
- Include a proper greeting.
- Write a clear and complete email.
- Use the requested tone.
- Include a professional closing.
- Make the email ready to copy and send.
- Do not provide explanations outside the email.
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        email = response.text

    except Exception as e:
        email = f"Error generating email: {str(e)}"

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "email": email
        }
    )