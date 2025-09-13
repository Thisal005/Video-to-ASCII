import cv2
import os

# ASCII characters (from dark to bright)
ASCII_CHARS = "@%#*+=-:. "

def resize_frame(frame, new_width=120):
    height, width = frame.shape
    aspect_ratio = height / width
    new_height = int(new_width * aspect_ratio * 0.55)  # adjust for font aspect ratio
    resized_frame = cv2.resize(frame, (new_width, new_height))
    return resized_frame

def frame_to_ascii(frame, new_width=120):
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    resized = resize_frame(gray_frame, new_width)
    ascii_image = ""
    for row in resized:
        for pixel in row:
            ascii_image += ASCII_CHARS[pixel // 25]
        ascii_image += "\n"
    return ascii_image

def play_video_ascii(video_path):
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Error: Could not open video.")
        return

    os.system("cls" if os.name == "nt" else "clear")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        ascii_frame = frame_to_ascii(frame, new_width=120)
        os.system("cls" if os.name == "nt" else "clear")
        print(ascii_frame)

       # Delay (controls speed)
        # 30 ms ≈ 33 fps, 40 ms ≈ 25 fps
        if cv2.waitKey(30) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


# Example usage
play_video_ascii("Video01.mp4")