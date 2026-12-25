from database import mark_attendance
import cv2
import json
import os

# Load trained model
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer.yml")

# Load student names
with open("labels.json", "r") as file:
    labels = json.load(file)

# Load face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# Start webcam
camera = cv2.VideoCapture(0)

print("Face Recognition Started!")
print("Press Q to exit")

while True:

    success, frame = camera.read()

    if not success:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    detected_faces = face_cascade.detectMultiScale(
        gray, 1.3, 5
    )

    for (x, y, w, h) in detected_faces:

        face = gray[y:y+h, x:x+w]

        face = cv2.resize(face, (100, 100))

        label, confidence = recognizer.predict(face)

        print("Label:", label)
        print("Confidence:", confidence)
        print("Registered Students:", labels)

        if confidence < 70 and str(label) in labels:
                name = labels[str(label)]
                color = (0, 255, 0)
                mark_attendance(name)

        else:
                name = "Unknown"
                color = (0, 0, 255)

        cv2.rectangle(
            frame,
            (x, y),
            (x+w, y+h),
            color,
            2
        )

        cv2.putText(
            frame,
            name,
            (x, y-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            color,
            2
        )

    cv2.imshow("Face Recognition Attendance", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()