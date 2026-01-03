import base64
import google.generativeai as genai
from src.config.settings import GOOGLE_API_KEY

genai.configure(api_key=GOOGLE_API_KEY)

def summarize_image(image_path):
    with open(image_path,"rb") as img:
        encoded = base64.b64encode(img.read()).decode()

    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(
        ["Summarize this financial document image", encoded]
    )
    return response.text
