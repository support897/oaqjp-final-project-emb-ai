"""Flask web deployment of the Emotion Detector application.

Running ``python3 server.py`` starts the web server on port 5000.
The home page lets a user type text, and the ``/emotionDetector``
route returns the emotion scores for that text.
"""

from flask import Flask, render_template, request

from EmotionDetection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/")
def render_index_page():
    """Render the home page of the Emotion Detector application."""
    return render_template("index.html")


@app.route("/emotionDetector")
def emotion_detector_route():
    """Return the emotion scores for the text given by the user.

    Blank input is an error: when no text is given, or the emotion
    detector cannot score it, the user is asked to try again.
    """
    text_to_analyze = request.args.get("textToAnalyze")
    if not text_to_analyze or not text_to_analyze.strip():
        return "Invalid text! Please try again."

    response = emotion_detector(text_to_analyze)
    if response["dominant_emotion"] is None:
        return "Invalid text! Please try again."

    return (
        "For the given statement, the system response is "
        f"'anger': {response['anger']}, "
        f"'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, "
        f"'joy': {response['joy']}, "
        f"'sadness': {response['sadness']}. "
        f"The dominant emotion is {response['dominant_emotion']}."
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
