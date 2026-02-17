"""
Task 36: Background subtraction (color-based) — segment by color range.
"""
import cv2
import numpy as np
from resources import get_image_path, ensure_downloaded


def run():
    ensure_downloaded()
    img = cv2.imread(get_image_path())
    if img is None:
        print("Could not read image.")
        return
    # Convert to HSV for easier color range
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    # Example: subtract "greenish" background (adjust range for your image)
    lower = np.array([35, 50, 50])
    upper = np.array([85, 255, 255])
    mask = cv2.inRange(hsv, lower, upper)
    # Foreground = where mask is 0 (not in range); background = where mask is 255
    fg = cv2.bitwise_and(img, img, mask=cv2.bitwise_not(mask))
    cv2.imshow("Original", img)
    cv2.imshow("Color-based mask", mask)
    cv2.imshow("Foreground (background removed)", fg)
    print("Task 36: Color-based background subtraction. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
