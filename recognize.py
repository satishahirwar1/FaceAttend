import cv2
import os
import json

# Dataset folder
dataset_path = "dataset"

# Create LBPH recognizer
recognizer = cv2.face.LBPHFaceRecognizer_create()

faces = []
labels = []

label_names = {}
current_label = 0

# Read student folders
for student_name in os.listdir(dataset_path):

    student_path = os.path.join(dataset_path, student_name)

    if not os.path.isdir(student_path):
        continue

    label_names[current_label] = student_name

    for image_name in os.listdir(student_path):

        if image_name.lower().endswith((".jpg", ".png")):

            image_path = os.path.join(
                student_path, image_name
            )

            image = cv2.imread(
                image_path, cv2.IMREAD_GRAYSCALE
            )

            if image is not None:
                image = cv2.resize(image, (100, 100))

                faces.append(image)
                labels.append(current_label)

    current_label += 1

# Check images
if len(faces) == 0:
    print("No face images found!")
else:

    # Train model
    recognizer.train(faces, __import__("numpy").array(labels))

    # Save trained model
    recognizer.save("trainer.yml")

    # Save student names
    with open("labels.json", "w") as file:
        json.dump(label_names, file)

    print("Training Completed Successfully!")
    print("Total Images:", len(faces))
    print("Total Students:", len(label_names))