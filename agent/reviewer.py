import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

_client = None


def _get_client():
    global _client
    if _client is None:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables. Please set it in your .env file.")
        _client = genai.Client(api_key=api_key)
    return _client


def review_code(code: str) -> str:
    prompt = f"""
        You are a code reviewer. Please review the following code and provide feedback on its quality, readability, and potential issues:
        
        Tasks:
        1. Identify any potential bugs or logical errors in the code.
        2. Assess the readability and maintainability of the code.
        3. Suggest improvements for code structure and style.
        Code to review:
        {code}
    """

    try:
        client = _get_client()
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Error during code review: {e}"

