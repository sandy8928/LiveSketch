import cv2

def live_sketch():
    cap = cv2.VideoCapture(0)  # 0 is default webcam

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    print("Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Convert to gray
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        # Invert gray image
        inverted = 155 - gray
        # Blur the inverted image
        blurred = cv2.GaussianBlur(inverted, (21, 21), 0)
        # Invert the blurred image
        inverted_blur = 255 - blurred
        # Create pencil sketch
        sketch = cv2.divide(gray, inverted_blur, scale=256.0)

        # Show the sketch
        cv2.imshow("Live Pencil Sketch", sketch)

        # Quit on 'q' key press
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    live_sketch()
