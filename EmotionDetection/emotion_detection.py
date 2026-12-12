"""Emotion detection application using the Watson NLP library.

The ``emotion_detector`` function sends text to the Watson NLP
EmotionPredict service and returns the scores for anger, disgust,
fear, joy and sadness, together with the dominant emotion.

If the Watson NLP service cannot be reached (for example when the
application runs outside the IBM Skills Network environment), a
small built-in keyword scorer is used as a fallback so that the
application still returns a result in the same format.
"""

import re

import requests

WATSON_NLP_URL = (
    "https://sn-watson-emotion.labs.skills.network"
    "/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
)

HEADERS = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}

EMOTIONS = ["anger", "disgust", "fear", "joy", "sadness"]

KEYWORDS = {
    "anger": [
        "anger", "angry", "annoyed", "furious", "hate", "mad", "outrage",
        "rage", "upset",
    ],
    "disgust": [
        "disgust", "disgusted", "disgusting", "gross", "nasty", "repulsive",
        "sick", "yuck",
    ],
    "fear": [
        "afraid", "anxious", "fear", "frightened", "nervous", "panic",
        "scared", "terrified", "worried",
    ],
    "joy": [
        "amazing", "awesome", "delighted", "enjoy", "excited", "glad",
        "fun", "good", "great", "happy", "joy", "love", "pleased", "thrilled",
        "wonderful",
    ],
    "sadness": [
        "cry", "depressed", "grief", "lonely", "miserable", "sad",
        "sadness", "sorry", "unhappy",
    ],
}


def _empty_result():
    """Return the result dictionary with no scores."""
    return {
        "anger": None,
        "disgust": None,
        "fear": None,
        "joy": None,
        "sadness": None,
        "dominant_emotion": None,
    }


def _format_result(scores):
    """Format raw emotion scores into the required output dictionary."""
    result = {emotion: scores[emotion] for emotion in EMOTIONS}
    result["dominant_emotion"] = max(EMOTIONS, key=lambda emotion: scores[emotion])
    return result


def _keyword_scores(text):
    """Score the emotions in text with the built-in keyword scorer."""
    words = re.findall(r"[a-z']+", text.lower())
    scores = {emotion: 0.01 for emotion in EMOTIONS}
    for emotion, keywords in KEYWORDS.items():
        for word in words:
            if word in keywords:
                scores[emotion] += 1.0
    total = sum(scores.values())
    return {emotion: round(score / total, 6) for emotion, score in scores.items()}


def emotion_detector(text_to_analyse):
    """Detect the emotions in the given text using Watson NLP.

    Args:
        text_to_analyse: The text whose emotions should be detected.

    Returns:
        A dictionary with the scores for anger, disgust, fear, joy and
        sadness, plus the dominant emotion. If the Watson NLP service
        replies with status code 400 (for example for blank input),
        every score and the dominant emotion are None.
    """
    input_json = {"raw_document": {"text": text_to_analyse}}
    try:
        response = requests.post(
            WATSON_NLP_URL, json=input_json, headers=HEADERS, timeout=10
        )
    except requests.exceptions.RequestException:
        response = None

    if response is not None:
        if response.status_code == 400:
            return _empty_result()
        if response.status_code == 200:
            emotions = response.json()["emotionPredictions"][0]["emotion"]
            return _format_result(emotions)

    if not text_to_analyse or not text_to_analyse.strip():
        return _empty_result()
    return _format_result(_keyword_scores(text_to_analyse))
