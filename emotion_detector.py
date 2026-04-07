from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def detect_emotion(text):
    scores = analyzer.polarity_scores(text)
    compound = scores['compound']

    if compound >= 0.05:
        emotion = 'positive'
    elif compound <= -0.05:
        emotion = 'negative'
    else:
        emotion = 'neutral'

    abs_score = abs(compound)
    if abs_score >= 0.6:
        intensity = 'strong'
    elif abs_score >= 0.25:
        intensity = 'moderate'
    else:
        intensity = 'slight'

    return {
        'emotion': emotion,
        'intensity': intensity,
        'score': compound
    }
