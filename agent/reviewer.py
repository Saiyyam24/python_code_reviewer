from google import genai
import os
from dotenv import load_dotenv
load_dotenv()

# The client gets the API key from the environment variable `GEMINI_API_KEY`.

def review_code(code: str):

    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    prompt = f"""
        You are a code reviewer. Please review the following code and provide feedback on its quality, readability, and potential issues:
        
        Tasks:
        1. Identify any potential bugs or logical errors in the code.
        2. Assess the readability and maintainability of the code.
        3. Suggest improvements for code structure and style.
        Code to review:
        {code}
    """

    response = client.models.generate_content(
        model="gemini-3-flash-preview", 
        contents=prompt     
    )
    print(response.text)
    return response.text

