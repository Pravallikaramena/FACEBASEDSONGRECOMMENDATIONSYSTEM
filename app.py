from flask import Flask, render_template, Response, request
from emotions import generate_frames
from songs import recommend_song
import base64
import cv2
import numpy as np

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/camera")
def camera():
    return render_template("camera.html")

@app.route("/video_feed")
def video_feed():
    return Response(generate_frames(), mimetype="multipart/x-mixed-replace; boundary=frame")

# Capture from the snapshot button (WebcamJS fallback)
@app.route("/capture", methods=["POST"])
def capture():
    image_data = request.form["image_data"]

    encoded = image_data.split(",")[1]
    decoded = base64.b64decode(encoded)

    np_arr = np.frombuffer(decoded, np.uint8)
    frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

    from emotions import detect_image_emotion
    emotion = detect_image_emotion(frame)

    songs = recommend_song(emotion)
    return render_template("result.html", mood=emotion, songs=songs)

if __name__ == "__main__":
    app.run(debug=True)
