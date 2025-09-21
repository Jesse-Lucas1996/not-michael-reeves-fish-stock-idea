
import cv2
import numpy as np
import time
from side import detect_which_side_of_screen
from get_random_stocks import get_two_random_stocks


KERNEL_SIZE = (5, 5)
SIGMA_X = 0
LOWER_ORANGE = np.array([3, 150, 150])
UPPER_ORANGE = np.array([13, 255, 255])
RESET_INTERVAL = 10
CIRCLE_COLOR = (0, 140, 255)
CIRCLE_THICKNESS = 3
FONT = cv2.QT_FONT_NORMAL
FONT_COLOR = (0, 255, 0)
FONT_SCALE = 1
FONT_THICKNESS = 2

def main():
    cam = cv2.VideoCapture(0)
    stocks = get_two_random_stocks('stocks.json')
    last_reset = time.time()
    while True:
        ret, frame = cam.read()
        if not ret:
            break
        if time.time() - last_reset > RESET_INTERVAL:
            stocks = get_two_random_stocks('stocks.json')
            last_reset = time.time()

        smoothed = cv2.GaussianBlur(frame, KERNEL_SIZE, SIGMA_X)
        hsv = cv2.cvtColor(smoothed, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, LOWER_ORANGE, UPPER_ORANGE)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        if contours:
            largest = max(contours, key=cv2.contourArea)
            (x, y), radius = cv2.minEnclosingCircle(largest)
            if radius > 10:
                cv2.circle(frame, (int(x), int(y)), int(radius), CIRCLE_COLOR, CIRCLE_THICKNESS)
                position = detect_which_side_of_screen(x, frame.shape[1])
                if position and position != "None":
                    if position == "left":
                        stock = stocks[0]
                    elif position == "right":
                        stock = stocks[1]
                    else:
                        stock = None
                    if stock:
                        cv2.putText(frame, f"Stock Bought: {stock}", (10, 30), FONT, FONT_SCALE, FONT_COLOR, FONT_THICKNESS)

        cv2.imshow("Orange Detection", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()