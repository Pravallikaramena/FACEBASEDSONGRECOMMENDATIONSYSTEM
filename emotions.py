import cv2
import numpy as np
from keras.models import load_model

# Load model
model = load_model("model_mini_XCEPTION.hdf5", compile=False)

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

emotion_labels = ['Angry','Disgust','Fear','Happy','Sad','Surprise','Neutral']


def detect_image_emotion(frame):
    """Used for snapshot POST capture"""
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    if len(faces) == 0:
        return "Neutral"

    (x, y, w, h) = faces[0]
    face_gray = gray[y:y+h, x:x+w]

    face_resized = cv2.resize(face_gray, (64, 64))
    face_norm = face_resized.astype("float32") / 255.0
    face_input = np.expand_dims(face_norm, axis=(0, -1))

    prediction = model.predict(face_input)
    emotion = emotion_labels[np.argmax(prediction)]
    return emotion


def generate_frames():
    """Live streaming feed with gold glow & emotion overlay"""
    cap = cv2.VideoCapture(0)

    while True:
        success, frame = cap.read()
        if not success:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            face_gray = gray[y:y+h, x:x+w]

            face_resized = cv2.resize(face_gray, (64, 64))
            face_norm = face_resized.astype("float32") / 255.0
            face_input = np.expand_dims(face_norm, axis=(0, -1))

            prediction = model.predict(face_input)
            emotion = emotion_labels[np.argmax(prediction)]

            # GLOWING GOLD BOX
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 215, 255), 3)
            cv2.putText(
                frame,
                emotion,
                (x, y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 215, 255),
                3
            )

        # Encode frame to send to browser
        ret, buffer = cv2.imencode(".jpg", frame)
        frame = buffer.tobytes()

        yield (b"--frame\r\n"
               b"Content-Type: image/jpeg\r\n\r\n" + frame + b"\r\n")
