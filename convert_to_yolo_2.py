import cv2
import json
from pathlib import Path
from ultralytics import YOLO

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

# Class IDs for our specific training setup (Total 81 classes: 0-80)
BALL_CLASS_ID = 80   # Custom class for ping pong ball
PERSON_CLASS_ID = 0  # COCO dataset class for person

def setup_directories():
    """Create YOLO directory structure for images and labels."""
    for split in ["train", "val"]:
        (OUTPUT_DIR / "images" / split).mkdir(parents=True, exist_ok=True)
        (OUTPUT_DIR / "labels" / split).mkdir(parents=True, exist_ok=True)

def process_video_annotations(json_path, video_path, split_name, video_name_prefix, ai_model):
    """
    Extract frames from video, format manual ball coordinates,
    and use YOLO to pseudo-label persons in the same frame.
    """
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

    # Iterate over all manually annotated frames in the JSON
    for frame_str, pos in annotations.items():
        frame_idx = int(frame_str)
        x_center = float(pos["x"])
        y_center = float(pos["y"])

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

        # 1. Save the extracted image frame
        cv2.imwrite(str(img_output_path), frame)

        # List to store all YOLO formatted bounding box strings for this frame
        frame_labels = []

        # 2. Normalize and append the manual ping pong ball annotation
        norm_x = x_center / FRAME_WIDTH
        norm_y = y_center / FRAME_HEIGHT
        norm_w = BALL_WIDTH_PX / FRAME_WIDTH
        norm_h = BALL_HEIGHT_PX / FRAME_HEIGHT
        frame_labels.append(f"{BALL_CLASS_ID} {norm_x:.6f} {norm_y:.6f} {norm_w:.6f} {norm_h:.6f}")

        # 3. Use AI to auto-detect and pseudo-label 'persons'
        # Filtering for class 0 (person) and setting confidence threshold to 0.6 to avoid background noise
        results = ai_model.predict(
            source=frame,
            classes=[PERSON_CLASS_ID],
            conf=0.6,
            verbose=False,
            device=0
        )

        # Parse AI results and append to our label list
        for result in results:
            if len(result.boxes) > 0:
                # Get normalized [x_center, y_center, width, height] directly from GPU/CPU tensor
                boxes_xywhn = result.boxes.xywhn.cpu().numpy()
                for box in boxes_xywhn:
                    frame_labels.append(f"{PERSON_CLASS_ID} {box[0]:.6f} {box[1]:.6f} {box[2]:.6f} {box[3]:.6f}")

        # 4. Save the combined labels (ball + persons) to the text file
        with open(lbl_output_path, "w") as lbl_file:
            lbl_file.write("\n".join(frame_labels) + "\n")

    cap.release()

def main():
    print("Starting comprehensive YOLO dataset conversion (Manual Ball + AI Person)...")
    setup_directories()

    # Initialize the YOLO model once to save overhead during the loop
    print("Loading pre-trained YOLO11x model for person pseudo-labeling...")
    model = YOLO("yolo11x.pt")

    # # Ensure model is strictly utilizing the GPU for faster frame processing
    # model.to("cuda")

    # Process Training Data (train_1 to train_5)
    train_json_dir = BALL_DATA_DIR / "train"
    train_video_dir = VIDEOS_DIR / "train"

    # for i in range(1, 6):
    for i in range(1, 2):
        json_file = train_json_dir / f"train_{i}.json"
        video_file = train_video_dir / f"game_{i}.mp4"
        process_video_annotations(json_file, video_file, "train", f"game_{i}", model)

    # Process Validation Data (test_1 to test_7)
    test_json_dir = BALL_DATA_DIR / "test"
    test_video_dir = VIDEOS_DIR / "test"

    # for i in range(1, 8):
    for i in range(1, 2):
        json_file = test_json_dir / f"test_{i}.json"
        video_file = test_video_dir / f"test_{i}.mp4"
        process_video_annotations(json_file, video_file, "val", f"test_{i}", model)

    print(f"Data conversion and pseudo-labeling completed successfully!")
    print(f"Your ready-to-train dataset is located at: {OUTPUT_DIR.absolute()}")

if __name__ == "__main__":
    main()
