from emotion_detector import detect_emotion
from voice_mapper import get_voice_params
from tts_engine import speak_and_save

def run(text):
    result = detect_emotion(text)
    params = get_voice_params(result)

    output_file = f"output/{result['emotion']}_{result['intensity']}.mp3"
    speak_and_save(text, params, output_file)

if __name__ == "__main__":
    test_sentences = [
        "I just got promoted! This is the best day of my life!",
        "The weather today is fine, nothing special.",
        "I can't believe this happened. Everything went wrong.",
    ]

    for sentence in test_sentences:
        run(sentence)
