from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

MY_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=MY_API_KEY)

try:
    response = client.models.generate_content(
    model="gemini-2.5-flash", 
    contents="Bana yazılımcılarla ilgili çok komik bir şaka yap."
    )

except Exception as e:
    print(f"Hata oluştu. \n")
    print(f"Hata detayı: {e}")
    
print(response.text)