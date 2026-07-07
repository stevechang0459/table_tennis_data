# verify_bbox_2.py
import cv2
import os
from pathlib import Path

# File path configurations
BASE_DIR = Path(".")
VIDEO_NAME = 'game_1'
VIDEO_PATH = BASE_DIR / "videos" / "train" / f"{VIDEO_NAME}.mp4"

# Redirect the path to read the generated YOLO text files instead of the raw JSON
LABELS_DIR = BASE_DIR / "yolo_dataset" / "labels" / "train"

def main():
    if not VIDEO_PATH.exists():
        print(f"Error: Video file not found at {VIDEO_PATH}")
        return
    if not LABELS_DIR.exists():
        print(f"Error: YOLO labels directory not found at {LABELS_DIR}")
        return

    # Open the video file
    cap = cv2.VideoCapture(str(VIDEO_PATH))
    if not cap.isOpened():
        print("Error: Could not open the video file.")
        return

    # Dynamically extract frame dimensions from the video file
    frame_width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    frame_height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)

    print("Playback started for Dataset Verification.")
    print("Controls: Press 'SPACE' to pause/resume, 'q' to quit.")

    frame_idx = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Reached the end of the video.")
            break

        # Construct the expected YOLO label filename for the current frame
        label_filename = f"{VIDEO_NAME}_frame_{frame_idx:05d}.txt"
        label_path = LABELS_DIR / label_filename

        # If a label file exists for this frame, parse and draw the boxes
        if label_path.exists():
            with open(label_path, "r") as f:
                lines = f.readlines()

            for line in lines:
                parts = line.strip().split()
                if len(parts) != 5:
                    continue

                # Extract class ID and normalized coordinates
                class_id = int(parts[0])
                norm_x = float(parts[1])
                norm_y = float(parts[2])
                norm_w = float(parts[3])
                norm_h = float(parts[4])

                # Denormalize YOLO coordinates back to absolute pixel values
                x_center = norm_x * frame_width
                y_center = norm_y * frame_height
                box_w = norm_w * frame_width
                box_h = norm_h * frame_height

                # Calculate Top-Left (pt1) and Bottom-Right (pt2) points for OpenCV
                pt1 = (int(x_center - box_w / 2), int(y_center - box_h / 2))
                pt2 = (int(x_center + box_w / 2), int(y_center + box_h / 2))

                # Assign colors and text labels based on the Class ID
                if class_id == 80:
                    color = (0, 255, 0)  # Green for Ping Pong Ball
                    label_text = "Ball"
                elif class_id == 0:
                    color = (255, 0, 0)  # Blue for Person
                    label_text = "Person"
                else:
                    color = (0, 255, 255) # Yellow for any unexpected classes
                    label_text = f"Class {class_id}"

                # Draw the bounding box
                cv2.rectangle(frame, pt1, pt2, color, 2)

                # Overlay the class name text above the bounding box
                cv2.putText(frame, label_text, (pt1[0], pt1[1] - 5),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

                # Draw the exact center point (Red)
                cv2.circle(frame, (int(x_center), int(y_center)), 2, (0, 0, 255), -1)

        # Overlay the current frame number for easy reference
        cv2.putText(frame, f"Frame: {frame_idx:05d}", (30, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

        # Resize the output window to fit on most screens (1920x1080 -> 960x540)
        display_frame = cv2.resize(frame, (960, 540))
        cv2.imshow(f'Verification: {VIDEO_PATH.name}', display_frame)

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
