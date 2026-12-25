import cv2
import os

# Create dataset folder
if not os.path.exists("dataset"):
    os.makedirs("dataset")

# Get student details
student_name = input("Enter Student Name: ")

# Create student folder
student_folder = os.path.join("dataset", student_name)

if not os.path.exists(student_folder):
    os.makedirs(student_folder)

# Load face detection model
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# Open webcam
camera = cv2.VideoCapture(0)

count = 0

print("Registration Started!")
print("Press S to capture face")
print("Press Q to exit")

while True:

    success, frame = camera.read()

    if not success:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray, 1.3, 5
    )

    for (x, y, w, h) in faces:

        cv2.rectangle(
            frame,
            (x, y),
            (x+w, y+h),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            "Face Detected",
            (x, y-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    cv2.imshow("Student Registration", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('s'):

        if len(faces) > 0:

            x, y, w, h = faces[0]

            face = gray[y:y+h, x:x+w]

            count += 1

            image_path = os.path.join(
                student_folder,
                f"{count}.jpg"
            )

            cv2.imwrite(image_path, face)

            print("Face Image Saved:", count)

        else:
            print("No face detected!")

    if key == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()

print("Registration Completed!")
print("Total Images:", count)