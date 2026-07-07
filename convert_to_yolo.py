# convert_to_yolo.py
import cv2
import json
import os
from pathlib import Path

# Configuration Parameters
BASE_DIR = Path(".")
BALL_DATA_DIR = BASE_DIR / "data" / "raw" / "ball_data"
VIDEOS_DIR = BASE_DIR / "videos"
OUTPUT_DIR = BASE_DIR / "yolo_dataset"

# Bounding Box Settings (Assuming the ball is roughly 20x20 pixels in 1080p)
BALL_WIDTH_PX = 20.0
BALL_HEIGHT_PX = 20.0
FRAME_WIDTH = 1920.0
FRAME_HEIGHT = 1080.0
CLASS_ID = 80  # 0 represents 'ping_pong_ball'

def setup_directories():
    """Create YOLO directory structure."""
    for split in ["train", "val"]:
        (OUTPUT_DIR / "images" / split).mkdir(parents=True, exist_ok=True)
        (OUTPUT_DIR / "labels" / split).mkdir(parents=True, exist_ok=True)

def process_video_annotations(json_path, video_path, split_name, video_name_prefix):
    """Extract frames from video and generate YOLO formatted labels."""
    if not json_path.exists():
        print(f"Warning: JSON file not found -> {json_path}")
        return
    if not video_path.exists():
        print(f"Warning: Video file not found -> {video_path}")
        return

    with open(json_path, "r") as f:
        annotations = json.load(f)

    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        print(f"Error: Failed to open video -> {video_path}")
        return

    print(f"Processing: {video_path.name} -> {len(annotations)} annotated frames")

    # Iterate over all annotated frames in the JSON
    for frame_str, coord in annotations.items():
        frame_idx = int(frame_str)
        x_center = float(coord["x"])
        y_center = float(coord["y"])

        # Skip invalid coordinates (-1, -1 means the ball is out of frame or occluded)
        if x_center < 0 or y_center < 0:
            continue

        # Set video to the specific frame
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
        ret, frame = cap.read()

        if not ret:
            print(f"Error: Could not read frame {frame_idx} in {video_path.name}")
            continue

        # Construct file names
        file_base_name = f"{video_name_prefix}_frame_{frame_idx:05d}"
        img_output_path = OUTPUT_DIR / "images" / split_name / f"{file_base_name}.jpg"
        lbl_output_path = OUTPUT_DIR / "labels" / split_name / f"{file_base_name}.txt"

        # Save the image
        cv2.imwrite(str(img_output_path), frame)

        # Normalize coordinates for YOLO format
        norm_x = x_center / FRAME_WIDTH
        norm_y = y_center / FRAME_HEIGHT
        norm_w = BALL_WIDTH_PX / FRAME_WIDTH
        norm_h = BALL_HEIGHT_PX / FRAME_HEIGHT

        # Save the label text file
        yolo_label_str = f"{CLASS_ID} {norm_x:.6f} {norm_y:.6f} {norm_w:.6f} {norm_h:.6f}\n"
        with open(lbl_output_path, "w") as lbl_file:
            lbl_file.write(yolo_label_str)

    cap.release()

def main():
    print("Starting YOLO dataset conversion...")
    setup_directories()

    # Process Training Data (train_1 to train_5 correspond to game_1 to game_5)
    train_json_dir = BALL_DATA_DIR / "train"
    train_video_dir = VIDEOS_DIR / "train"

    for i in range(1, 6):
        json_file = train_json_dir / f"train_{i}.json"
        video_file = train_video_dir / f"game_{i}.mp4"
        process_video_annotations(json_file, video_file, "train", f"game_{i}")

    # Process Validation/Test Data (test_1 to test_7)
    test_json_dir = BALL_DATA_DIR / "test"
    test_video_dir = VIDEOS_DIR / "test"

    for i in range(1, 8):
        json_file = test_json_dir / f"test_{i}.json"
        video_file = test_video_dir / f"test_{i}.mp4"
        process_video_annotations(json_file, video_file, "val", f"test_{i}")

    print(f"Conversion completed successfully! Dataset saved at: {OUTPUT_DIR.absolute()}")

if __name__ == "__main__":
    main()
