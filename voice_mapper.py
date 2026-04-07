BASE_PROFILES = {
    'positive': {'rate': 185, 'volume': 1.0, 'pitch_label': 'high'},
    'neutral': {'rate': 155, 'volume': 0.85, 'pitch_label': 'mid'},
    'negative': {'rate': 120, 'volume': 0.65, 'pitch_label': 'low'}
}

INTENSITY_MODIFIERS = {
    'slight': {'rate_delta': 0, 'volume_delta': 0.0},
    'moderate': {'rate_delta': 10, 'volume_delta': 0.05},
    'strong': {'rate_delta': 25, 'volume_delta': 0.10},
}

def get_voice_params(emotion_result):
    emotion = emotion_result['emotion']
    intensity = emotion_result['intensity']

    profile = BASE_PROFILES[emotion].copy()
    modifier = INTENSITY_MODIFIERS[intensity]

    if emotion == 'positive':
        profile['rate'] += modifier['rate_delta']
        profile['volume'] += modifier['volume_delta']
    elif emotion == 'negative':
        profile['rate'] -= modifier['rate_delta']
        profile['volume'] -= modifier['volume_delta']

    profile['rate'] = max(80, min(250, profile['rate']))
    profile['volume'] = max(0.2, min(1.0, profile['volume']))

    return profile
