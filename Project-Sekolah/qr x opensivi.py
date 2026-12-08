import cv2
kamera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
detector = cv2.QRCodeDetector()
while True:
    ret, frame = kamera.read()
    if not ret:
        break
    data, bbox, _ = detector.detectAndDecode(frame)
    if data:
        print("QR Code:", data)
        break
    cv2.imshow("Scanner QR", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
kamera.release()
cv2.destroyAllWindows()
