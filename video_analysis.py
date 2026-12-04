
import cv2
import os


def extract_video_frames(video_path, output_dir):
    os.makedirs(output_dir, exist_ok=True)

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise ValueError("Unable to open video file")

    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(
        cap.get(cv2.CAP_PROP_FRAME_COUNT)
    )

    duration = (
        total_frames / fps if fps > 0 else 0
    )

    extracted = []
    frame_number = 0

    while True:
        success, frame = cap.read()

        if not success:
            break

        if frame_number % max(int(fps), 1) == 0:
            filename = f"frame_{frame_number}.jpg"
            path = os.path.join(output_dir, filename)

            cv2.imwrite(path, frame)
            extracted.append(filename)

        frame_number += 1

    cap.release()

    return {
        "fps": fps,
        "total_frames": total_frames,
        "duration_seconds": round(duration, 2),
        "extracted_frames": extracted
    }
