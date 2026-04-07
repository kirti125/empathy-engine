import requests
import os

API_KEY = "YOUR_API_KEY_HERE"

# You can try different voices from ElevenLabs dashboard
VOICE_ID = "EXAVITQu4vr4xnSDxMaL"  # Default voice

def speak_and_save(text, voice_params, output_path="output/result.mp3"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Adjust stability based on emotion
    if voice_params['pitch_label'] == 'high':
        stability = 0.3   # more expressive
    elif voice_params['pitch_label'] == 'low':
        stability = 0.7   # calmer / duller
    else:
        stability = 0.5

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"

    headers = {
        "xi-api-key": "sk_5e24bfa38d5bdb9ee1a46791206e94e4a8ea1320096a0dcd",
        "Content-Type": "application/json"
    }

    data = {
        "text": text,
        "voice_settings": {
            "stability": stability,
            "similarity_boost": 0.8
        }
    }

    response = requests.post(url, json=data, headers=headers)

    if response.status_code == 200:
        with open(output_path, "wb") as f:
            f.write(response.content)
        print(f"Audio saved to: {output_path}")
    else:
        print("Error:", response.text)
