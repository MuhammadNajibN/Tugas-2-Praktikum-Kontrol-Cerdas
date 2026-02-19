import cv2
import mediapipe as mp
mpose = mp.solutions.pose #inisiasi media pipe pose
pose = mpose.Pose()
cap = cv2.VideoCapture(0) #video dari webcam

while True:
    success, img = cap.read()
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    hasil = pose.process(imgRGB)

    if hasil.pose_landmarks:
        print ("Terdeteksi")
    else:
        print("Tidak Terdeteksi")

    cv2.imshow("webcam",img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()