import cv2
import json
from pathlib import Path

# File path configurations
BASE_DIR = Path(".")
JSON_PATH = BASE_DIR / "data" / "raw" / "ball_data" / "train" / "train_5.json"
VIDEO_PATH = BASE_DIR / "videos" / "train" / "game_5.mp4"

# Bounding Box Settings
BOX_SIZE = 20.0

def main():
    if not JSON_PATH.exists() or not VIDEO_PATH.exists():
        print("Error: JSON or Video file not found. Please check your paths.")
        return

    # Load annotations into memory
    with open(JSON_PATH, "r") as f:
        annotations = json.load(f)

    # Open the video file
    cap = cv2.VideoCapture(str(VIDEO_PATH))
    if not cap.isOpened():
        print("Error: Could not open the video file.")
        return

    print("Playback started.")
    print("Controls: Press 'SPACE' to pause/resume, 'q' to quit.")

    frame_idx = 0
    half_size = int(BOX_SIZE / 2)

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Reached the end of the video.")
            break

        frame_str = str(frame_idx)

        # Check if the current frame has a ball annotation
        if frame_str in annotations:
            pos = annotations[frame_str]
            x_center = float(pos["x"])
            y_center = float(pos["y"])

            # Only draw if coordinates are valid (>= 0)
            if x_center >= 0 and y_center >= 0:
                # Calculate Top-Left (pt1) and Bottom-Right (pt2) points
                pt1 = (int(x_center) - half_size, int(y_center) - half_size)
                pt2 = (int(x_center) + half_size, int(y_center) + half_size)

                # Draw the bounding box (Green)
                cv2.rectangle(frame, pt1, pt2, (0, 255, 0), 2)

                # Draw the exact center point (Red)
                cv2.circle(frame, (int(x_center), int(y_center)), 2, (0, 0, 255), -1)

        # Overlay the current frame number for easy reference
        cv2.putText(frame, f"Frame: {frame_idx:05d}", (30, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

        # Resize the output window to fit on most screens (1920x1080 -> 960x540)
        display_frame = cv2.resize(frame, (960, 540))
        cv2.imshow(f'{VIDEO_PATH}', display_frame)

        # Wait for 20ms and check for user key presses
        key = cv2.waitKey(20) & 0xFF

        if key == ord('q'):
            # Quit the playback
            break
        elif key == ord(' '):
            # Pause playback until spacebar is pressed again
            print(f"Paused at frame {frame_idx}. Press 'SPACE' to resume.")
            while True:
                resume_key = cv2.waitKey(0) & 0xFF
                if resume_key == ord(' '):
                    print("Resumed.")
                    break
                elif resume_key == ord('q'):
                    cap.release()
                    cv2.destroyAllWindows()
                    return

        frame_idx += 1

    # Cleanup resources
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
