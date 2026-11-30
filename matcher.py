import json
import os

from google import genai
from google.genai import types

MODEL = "gemini-2.5-flash"  # check Google AI Studio for a current free model name


def get_key():
    """Read the API key from Streamlit secrets (deployed) or an environment variable (Codespaces)."""
    try:
        import streamlit as st
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return os.environ.get("GEMINI_API_KEY")


def run_match(api_key, system_prompt, resume, jd):
    if not resume.strip() or not jd.strip():
        return {"error": "Resume and job description are both required."}
    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=MODEL,
            contents=f"RESUME:\n{resume}\n\nJOB DESCRIPTION:\n{jd}",
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                response_mime_type="application/json",
                temperature=0.3,
            ),
        )
        data = json.loads(response.text)
        if not isinstance(data, dict):
            return {"error": "The model returned an unexpected format. Try again."}
        return data
    except json.JSONDecodeError:
        return {"error": "The model did not return valid JSON. Try again."}
    except Exception as e:
        return {"error": f"API error: {e}"}
