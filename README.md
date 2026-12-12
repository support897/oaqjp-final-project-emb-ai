# Emotion Detector

Final project

Final project for the IBM course **Developing AI Applications with Python and Flask**.

The Emotion Detector is an AI-based web application that uses the Watson NLP
library to detect the emotions in a piece of text. For any text the user
enters, it returns the scores for **anger**, **disgust**, **fear**, **joy**
and **sadness**, and names the dominant emotion.

## Project structure

- `EmotionDetection/emotion_detection.py` — the emotion detection application
  function, `emotion_detector`, which calls the Watson NLP EmotionPredict
  service and formats the output.
- `EmotionDetection/__init__.py` — makes `EmotionDetection` an importable
  package and exposes `emotion_detector`.
- `server.py` — the Flask web deployment of the application, with error
  handling for blank input.
- `test_emotion_detection.py` — unit tests for the five emotions.
- `templates/index.html` and `static/mywebscript.js` — the web page.

## How to run

```bash
pip install -r requirements.txt
python3 server.py
```

Then open http://localhost:5000/ in a browser, type some text and click
**Run Sentiment Analysis**.

## How to test

```bash
python3 -m unittest test_emotion_detection.py
pylint server.py
```
