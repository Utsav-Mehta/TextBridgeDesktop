import google.generativeai as genai
import os

def ask_gemini(image, question):
    """
    Sends an image and a question to Gemini and returns the response.
    """

    try:
        genai.configure(api_key="USE_YOUR_API_KEY")
        model = genai.GenerativeModel('gemini-2.0-flash')
        
        # Prepare content
        content = [question, image]
        
        response = model.generate_content(content)
        return response.text
    except Exception as e:
        return f"Error communicating with Gemini: {e}"
