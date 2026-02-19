import cv2
import os

name = input("Enter Student Name: ")

path = f"dataset/{name}"
os.makedirs(path, exist_ok=True)

cam = cv2.VideoCapture(0)
count = 0

while True:
    ret, frame = cam.read()
    cv2.imshow("Capture Images", frame)

    cv2.imwrite(f"{path}/{count}.jpg", frame)
    count += 1

    if count >= 50:
        break

    if cv2.waitKey(1) == 27:
        break

cam.release()
cv2.destroyAllWindows()
