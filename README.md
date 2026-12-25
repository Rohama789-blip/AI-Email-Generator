# 🤖 AI Email Generator

An AI-powered email generator built with **FastAPI** and **Google Gemini AI**.
The application generates professional, ready-to-send emails based on the recipient, purpose, and selected tone.

## 🌐 Live Demo

Try the deployed application: **[AI Email Generator](https://ai-email-generator-eight.vercel.app)**

## ✨ Features

* 🤖 AI-powered email generation
* 👤 Recipient name input
* 📝 Email purpose input
* 🎨 Multiple tones:

  * Professional
  * Friendly
  * Formal
* 📧 Automatic subject line generation
* 📋 Copy generated email with one click
* ⚡ FastAPI backend
* 🎨 Modern responsive web interface
* 🔐 API key protected using environment variables

## 🛠️ Technologies Used

* **Python**
* **FastAPI**
* **Google Gemini AI**
* **Jinja2**
* **HTML5**
* **CSS3**
* **Uvicorn**
* **python-dotenv**

## 📁 Project Structure

```text
AI-Email-Generator/
│
├── main.py
├── requirements.txt
├── .gitignore
├── .env
│
├── templates/
│   └── index.html
│
└── venv/
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Email-Generator
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

**Never upload your `.env` file or API key to GitHub.**

## ▶️ Run the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Open the application in your browser:

```text
http://127.0.0.1:8000
```

## 🧠 How It Works

1. Enter the recipient's name.
2. Enter the purpose of the email.
3. Select the desired tone.
4. Click **Generate Email**.
5. Gemini AI generates a complete email.
6. Copy the generated email and use it directly.

## 🔐 Environment Variables

The application requires the following environment variable:

| Variable         | Description           |
| ---------------- | --------------------- |
| `GEMINI_API_KEY` | Google Gemini API key |

The `.env` file is excluded from Git using `.gitignore`.

## 🎓 Assignment

This project was created as an **AI Email Generator** application using FastAPI and Google Gemini AI.

### Input

* Recipient Name
* Email Purpose
* Tone

### Output

A complete AI-generated email containing:

* Subject
* Greeting
* Email Body
* Professional Closing



