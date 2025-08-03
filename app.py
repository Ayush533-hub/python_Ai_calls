from flask import Flask, render_template, request, jsonify
import speech_recognition as sr
import pyttsx3
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
#genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
genai.configure(api_key="AIzaSyAQ6goVZzv0OWjtTyDIYtTl9q077PlwT0o")
app = Flask(__name__)

# Ensure the necessary directories exist
if not os.path.exists("static"):
    os.makedirs("static")

# Initialize text-to-speech engine
engine = pyttsx3.init()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/listen', methods=['POST'])
def listen():
    recognizer = sr.Recognizer()
    
    if 'audio' not in request.files:
        return jsonify({'error': 'No audio file uploaded'}), 400
    
    audio_file = request.files['audio']
    
    try:
        with sr.AudioFile(audio_file) as source:
            audio_data = recognizer.record(source)
            text = recognizer.recognize_google(audio_data)
            return jsonify({'text': text})
    except sr.UnknownValueError:
        return jsonify({'error': 'Could not understand audio'}), 400
    except sr.RequestError:
        return jsonify({'error': 'Speech service unavailable'}), 503

@app.route('/process', methods=['POST'])
def process():
    data = request.json
    prompt = data.get('prompt')
    
       # model = genai.GenerativeModel('gemini-pro')
    if not prompt:
        return jsonify({'error': 'No prompt provided'}), 400
    
    try:
       model = genai.GenerativeModel('models/gemini-2.5-flash')
       response = model.generate_content(prompt)
       result = response.text.strip()
       return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/speak', methods=['POST'])
def speak():
    data = request.json
    text = data.get('text')
    
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    
    try:
        output_file = "static/output.mp3"
        engine.save_to_file(text, output_file)
        engine.runAndWait()
        return jsonify({'audio_url': output_file})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
