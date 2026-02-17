"""
Task 35: Put text on image.
"""
import cv2
from resources import get_image_path, ensure_downloaded


def run():
    ensure_downloaded()
    img = cv2.imread(get_image_path())
    if img is None:
        print("Could not read image.")
        return
    result = img.copy()
    cv2.putText(result, "Computer Vision Lab", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 2)
    cv2.putText(result, "OpenCV", (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 1)
    cv2.imshow("Original", img)
    cv2.imshow("Text on Image", result)
    print("Task 35: Text on image. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
