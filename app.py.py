from flask import Flask, render_template, request, jsonify
import wikipedia
import requests

app = Flask(__name__)

# Önceden tanımlı sorular
predefined = {
    "adın ne": "Ben senin mini AI asistanınım.",
    "nasılsın": "İyiyim, sen nasılsın?",
    "merhaba": "Merhaba! Sana nasıl yardımcı olabilirim?"
}

# Wikipedia Türkçe
wikipedia.set_lang("tr")

@app.route('/')
def home():
    return render_template('index.html')

# Genel soru (Wikipedia + predefined)
@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    question = data.get('question', '').lower()

    if question in predefined:
        return jsonify({'answer': predefined[question]})

    try:
        summary = wikipedia.summary(question, sentences=2, auto_suggest=True)
    except:
        summary = "Üzgünüm, bunu Wikipedia'da bulamadım."

    return jsonify({'answer': summary})

# Hava durumu
@app.route('/weather', methods=['POST'])
def weather():
    data = request.get_json()
    city = data.get('city', 'İstanbul')

    api_key = "API_KEY_BURAYA"  # OpenWeatherMap key koy
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric&lang=tr"

    response = requests.get(url).json()

    try:
        desc = response['weather'][0]['description']
        temp = response['main']['temp']
        answer = f"{city} için hava {desc}, sıcaklık {temp}°C."
    except:
        answer = "Hava durumu alınamadı."

    return jsonify({'answer': answer})

# Yol tarifi
@app.route('/navigate', methods=['POST'])
def navigate():
    data = request.get_json()
    start = data.get('start')
    end = data.get('end')

    if start and end:
        url = f"https://www.google.com/maps/dir/{start}/{end}"
        answer = f"Yol tarifi hazır: {url}"
    else:
        answer = "Başlangıç ve varış noktası gerekli."

    return jsonify({'answer': answer})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)
