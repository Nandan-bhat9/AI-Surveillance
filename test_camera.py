import cv2

from camera.stream import CameraStream

camera = CameraStream(0)

while True:

    frame = camera.read()

    if frame is None:
        continue

    cv2.imshow("Camera Test", frame)

    key = cv2.waitKey(1)

    if key == ord('q'):
        break

camera.release()

cv2.destroyAllWindows()