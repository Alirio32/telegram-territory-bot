import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

# 🔑 Token del bot de Telegram (obtenido de BotFather)
TELEGRAM_TOKEN = os.environ.get('TELEGRAM_TOKEN', 'TU_TOKEN_AQUI')
TELEGRAM_API_URL = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}"

# 🔗 Enlace base para visualizar imágenes de Drive
drive_base = "https://drive.google.com/uc?export=view&id="

# 📁 Diccionario de mapas visuales (igual que WhatsApp)
visual_menu = {
    "1": {
        "title": "Muestra de los mapas del territorio",
        "options": {
            "1": {"name": "Territorio en general", "image": "1OELd44GsXQR3SsagL94nfRLxfja0yUUk"},
            "2": {"name": "T01", "image": "1fxHvYVQX8ekB0T7x3xEAzt9ZHJf2VHjW"},
            "3": {"name": "T02", "image": "1T7Iih4WKGo6toa4MHQi3ehlLkYbo4_KN"},
            "4": {"name": "T03", "image": "15CXoxuQknplTVmuiGT3V4idO5u9xbLHn"},
            "5": {"name": "T04", "image": "1WbB0s6gV-nqwgrakq8CoA04A1jN-DDgB"},
            "6": {"name": "T05", "image": "1VSig09CSXUbaDREAJuAK7k-lzlXjCakL"},
            "7": {"name": "T06", "image": "19rUvx5O5fapBv8JZk5oH0WL7Kyazr7av"},
            "8": {"name": "T07", "image": "1bHZnsIfN99xtMhNFs2haukwAXKjXb64x"},
            "9": {"name": "T08", "image": "1PflgqPYZd3M58Bl3X9qRyf5mM08kVAY4"},
            "10": {"name": "T09", "image": "15ppKYBzRnQHddPj44nYkzTjBRaiQfuUw"},
            "11": {"name": "T10", "image": "1YiA0LpvKWjgzkQ2J-FXD8dqOMYexmxtZ"},
            "12": {"name": "T11", "image": "1-1wWtUrRSzq-TvHTkGfDynm_YkSW7d1c"},
            "13": {"name": "T12", "image": "1ZcG19IR0iAaDZdQmFTxldMhfs5z4OhGT"},
            "14": {"name": "T13", "image": "1xivH8XKC5KacY2ZUTAwhUlligHxhKCoY"},
            "15": {"name": "T14", "image": "1N8g5o2e3GLcwQCL0Jor9DKqtdDsHS-rY"},
            "16": {"name": "T15", "image": "1oC8VdhomEQbXo21YgCf1jcb5xyewkLxR"},
            "17": {"name": "T16", "image": "1VJD4ThrCTLrNOl49P4NUHKs5SBpoyFI0"},
            "18": {"name": "T17", "image": "1F1Sne7BHEIwzk4rN8zc7TcIO12Exri8Y"}
        }
    }
}

def send_message(chat_id, text):
    """Envía mensaje de texto a Telegram"""
    url = f"{TELEGRAM_API_URL}/sendMessage"
    data = {
        'chat_id': chat_id,
        'text': text,
        'parse_mode': 'HTML'
    }
    requests.post(url, data=data)

def send_photo(chat_id, photo_url, caption=""):
    """Envía imagen a Telegram"""
    url = f"{TELEGRAM_API_URL}/sendPhoto"
    data = {
        'chat_id': chat_id,
        'photo': photo_url,
        'caption': caption
    }
    requests.post(url, data=data)

@app.route(f'/webhook/{TELEGRAM_TOKEN}', methods=['POST'])
def telegram_webhook():
    data = request.get_json()
    
    if 'message' in data:
        message = data['message']
        chat_id = message['chat']['id']
        user_msg = message.get('text', '').strip().lower()
        
        print(f"📩 Mensaje recibido: {user_msg}")  # Para depuración
        
        # 🏁 Menú principal
        if user_msg in ['/start', 'hola', 'menu']:
            response_text = (
                "🗺️ <b>Bienvenido al explorador de mapas del territorio.</b>\n\n"
                "Selecciona una categoría para continuar:\n\n"
                "1️⃣ Ver Mapas del Territorio\n"
                "2️⃣ Información General\n"
                "3️⃣ Ayuda\n\n"
                "✏️ Escribe el número de la opción."
            )
            send_message(chat_id, response_text)
        
        # 📂 Submenú de mapas
        elif user_msg in visual_menu:
            submenu = visual_menu[user_msg]["options"]
            reply = f"🔍 <b>{visual_menu[user_msg]['title']}:</b>\n\n"
            for key, val in submenu.items():
                reply += f"{key}. {val['name']}\n"
            reply += "\n✏️ Escribe el número del mapa que deseas ver."
            send_message(chat_id, reply)
        
        # ℹ️ Información general
        elif user_msg == "2":
            response_text = "ℹ️ Los mapas presentados corresponden a datos recopilados en campo y fuentes públicas. Su propósito es apoyar la toma de decisiones de la predicación."
            send_message(chat_id, response_text)
        
        # 🆘 Ayuda
        elif user_msg == "3":
            response_text = (
                "🆘 <b>Ayuda:</b>\n"
                "- Escribe /start para comenzar.\n"
                "- Luego selecciona una opción por número.\n"
                "- Si eliges '1', podrás ver 18 mapas y escribir el número de cada uno para visualizarlo."
            )
            send_message(chat_id, response_text)
        
        # 🖼️ Mostrar imagen seleccionada
        else:
            found = False
            for category in visual_menu.values():
                if user_msg in category["options"]:
                    found = True
                    item = category["options"][user_msg]
                    image_url = drive_base + item["image"]
                    send_photo(chat_id, image_url, f"🖼️ {item['name']}")
                    break
            
            if not found:
                response_text = "❌ Opción no reconocida.\nEscribe /start para ver las opciones disponibles."
                send_message(chat_id, response_text)
    
    return jsonify({'status': 'ok'})

@app.route('/')
def index():
    return "🤖 Bot de Telegram activo - Mapas Territoriales"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
