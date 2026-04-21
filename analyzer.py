import google.generativeai as genai
import json
import os
from dotenv import load_dotenv
from prompts import ANALYSIS_PROMPT

load_dotenv()


api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.5-flash")


def analyse_resume(job_description: str, resume_text: str) -> dict:
    prompt = ANALYSIS_PROMPT.format(
        job_description=job_description,
        resume_text=resume_text
    )
    response = model.generate_content(
        prompt,
        generation_config=genai.GenerationConfig(
            response_mime_type="application/json"
        )
    )
    return json.loads(response.text)