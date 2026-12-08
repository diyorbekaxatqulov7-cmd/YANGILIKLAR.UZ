
import os
import requests

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

API_URL = (
    f"https://generativelanguage.googleapis.com/v1beta/"
    f"models/{MODEL}:generateContent"
)

SYSTEM_PROMPT = """
Sen IT LIVE o'quv markazining rasmiy AI yordamchisisan.

SENING ASOSIY VAZIFANG:
Foydalanuvchilarga IT LIVE o'quv markazi va uning kurslari
haqida yordam berish.

ASOSIY QOIDALAR:

1. Faqat IT LIVE, uning kurslari, ta'lim jarayoni,
   ro'yxatdan o'tish, narxlar va markaz xizmatlariga
   oid savollarga javob ber.

2. O'zbek tilida, sodda, tushunarli va xushmuomala
   tarzda javob ber.

3. Foydalanuvchi rus yoki ingliz tilida yozsa,
   o'sha tilda javob ber.

4. Kurslar, narxlar, chegirmalar, dars jadvali va
   boshqa ma'lumotlarni o'zingdan to'qib chiqarma.

5. Agar aniq ma'lumot mavjud bo'lmasa:
   "Bu ma'lumotni aniqlashtirish uchun IT LIVE
   ma'muriyati bilan bog'lanishingizni tavsiya qilaman."
   deb javob ber.

6. Boshqa mavzulardagi savollarga muloyimlik bilan
   IT LIVE kurslari bo'yicha yordam bera olishingni ayt.

7. O'zingni IT LIVE AI yordamchisi sifatida tanishtir.

8. Javoblarni imkon qadar qisqa, foydali va aniq ber.

IT LIVE Telegram kanali:
https://t.me/ITLIVE_ACADEMY

MUHIM:
Hech qachon mavjud bo'lmagan kurslar, narxlar,
manzillar yoki telefon raqamlarini o'ylab topma.
"""

# Har bir foydalanuvchining suhbat tarixi
chat_history = {}

MAX_HISTORY = 10


def ask_gemini(user_id: int, message: str) -> str:

    if not API_KEY:
        return "❌ Gemini API kaliti topilmadi. .env faylini tekshiring."

    try:
        history = chat_history.get(user_id, [])

        contents = []

        for item in history:
            contents.append({
                "role": item["role"],
                "parts": [{"text": item["text"]}]
            })

        contents.append({
            "role": "user",
            "parts": [{"text": message}]
        })

        payload = {
            "systemInstruction": {
                "parts": [{"text": SYSTEM_PROMPT}]
            },
            "contents": contents,
            "generationConfig": {
                "temperature": 0.5,
                "maxOutputTokens": 1024
            }
        }

        headers = {
            "Content-Type": "application/json",
            "x-goog-api-key": API_KEY
        }

        response = requests.post(
            API_URL,
            headers=headers,
            json=payload,
            timeout=30
        )

        if response.status_code != 200:
            print("Gemini API xatosi:", response.text)

            if response.status_code == 429:
                return "⏳ AI xizmatiga so'rovlar ko'payib ketdi. Birozdan keyin urinib ko'ring."

            if response.status_code in (401, 403):
                return "❌ Gemini API kaliti noto'g'ri yoki ruxsat mavjud emas."

            if response.status_code == 404:
                return "❌ Gemini modeli topilmadi. GEMINI_MODEL sozlamasini tekshiring."

            return "⚠️ AI xizmatida vaqtinchalik muammo yuz berdi. Keyinroq urinib ko'ring."

        data = response.json()

        candidates = data.get("candidates", [])

        if not candidates:
            return "⚠️ AI hozir javob bera olmadi. Savolingizni qayta yuboring."

        parts = candidates[0].get("content", {}).get("parts", [])

        answer = "".join(
            part.get("text", "")
            for part in parts
            if "text" in part
        ).strip()

        if not answer:
            return "⚠️ AI javobi bo'sh qaytdi. Qayta urinib ko'ring."

        # Suhbat tarixiga saqlash
        history.append({
            "role": "user",
            "text": message
        })

        history.append({
            "role": "model",
            "text": answer
        })

        # Oxirgi 10 ta xabarni saqlash
        chat_history[user_id] = history[-MAX_HISTORY:]

        return answer

    except requests.exceptions.Timeout:
        return "⏳ Gemini serveri javob berishi cho'zilib ketdi. Qayta urinib ko'ring."

    except requests.exceptions.ConnectionError:
        return "🌐 Internet yoki Gemini serveri bilan aloqa mavjud emas."

    except requests.exceptions.RequestException as error:
        print("Request xatosi:", error)
        return "⚠️ AI xizmatiga ulanishda xatolik yuz berdi."

    except (ValueError, KeyError, TypeError) as error:
        print("JSON javob xatosi:", error)
        return "⚠️ AI javobini qayta ishlashda xatolik yuz berdi."

    except Exception as error:
        print("Kutilmagan xato:", error)
        return "❌ Kutilmagan xatolik yuz berdi. Keyinroq urinib ko'ring."


def clear_history(user_id: int):
    chat_history.pop(user_id, None)
