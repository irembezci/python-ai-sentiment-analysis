from google import genai
import json
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

class SentimentAnalyzer:
    def __init__(self):
        try:
            self.client = genai.Client(api_key=GEMINI_API_KEY)
            self.model_id = "gemini-2.5-flash"
        except Exception as e:
            print(f"Bağlantı hatası {e}")

    def analyze_text(self, text):
        if not text:
            return {"error": "Boş metin gönderildi."}

        prompt = f"""Sen profesyonel bir duygu analizi ve dil uzmanısın. Aşağıdaki metni analiz edin ve duygu durumunu belirt.

{ text }

Lütfen yanıtını SADECE (başka giçbir açıklama olmadan) aşağıdaki JSON formatında ver:

{{
    "sentiment": "Pozitif, Negatif veya Nötr",
    "score": "0 ile 100 arasında bir değer, pozitif duygular için 100'e yakın, negatif duygular için 0'a yakın",
    "summary": "Metnin kısa bir özeti",
    "language": "Metnin dili (örneğin: Türkçe, İngilizce)"
}}
"""
        try:
            response = self.client.models.generate_content(model=self.model_id, contents=prompt)
            clean_text = response.text.replace("```json", "").replace("```", "")
            result = json.loads(clean_text)
            return result
        except Exception as e:
            print({"error": f"API çağrısı sırasında bir hata oluştu: {e}"})
            return {
                "sentiment": "Hata",
                "score": 0,
                "summary": "API çağrısı sırasında bir hata oluştu.",
                "language": "Bilinmiyor",
                "error_detail": str(e)
            }

if __name__ == "__main__":
                analizci = SentimentAnalyzer()

                ornek_yorum = "Ürünü beğendim ama kargo çok geç kaldı, biraz sinirlendim."
                sonuc = analizci.analyze_text(ornek_yorum)
                print(sonuc)