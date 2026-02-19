import cv2
import os
import numpy as np

dataset_path = "dataset"

faces = []
labels = []
label_ids = {}
current_id = 0

for student in os.listdir(dataset_path):
    label_ids[student] = current_id
    student_path = os.path.join(dataset_path, student)

    for img in os.listdir(student_path):
        img_path = os.path.join(student_path, img)
        face_img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)

        faces.append(face_img)
        labels.append(current_id)

    current_id += 1

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.train(faces, np.array(labels))

recognizer.save("trainer/trainer.yml")

print("Training Complete!")
