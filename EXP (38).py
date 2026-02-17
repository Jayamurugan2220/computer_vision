"""
Task 34: Create circle on white image.
"""
import cv2
import numpy as np


def run():
    img = np.ones((400, 500, 3), dtype=np.uint8)
    img[:] = (255, 255, 255)
    # Circle: center (x,y), radius, color, thickness (-1 = filled)
    cv2.circle(img, (250, 200), 80, (0, 165, 255), 3)
    cv2.imshow("Circle on White", img)
    print("Task 34: Circle on white image. Close window to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
