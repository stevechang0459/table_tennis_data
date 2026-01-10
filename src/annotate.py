import cv2
import json
import os
from maps import point_map, stroke_map, body_map, leg_map

# Variables
video = "game_1"
label_of_interest = "left_forehand_loop"

directory = "train" if "game" in video else "test"
json_path = f"../data/raw/game_data/{directory}/{video}.json"
video_path = f"../videos/{directory}/{video}.mp4"

# Precompute indices for labels of interest
with open(json_path, "r") as f:
    event_frames = json.load(f)

label_indices = [int(f) for f, lbl in event_frames.items() if label_of_interest in lbl]
current_idx = 0

# Open the video file
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Could not open video file.")
    exit()

frame_total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
current_frame = 0

# Helper functions
def save_annotation(current_frame, point_label):
    event_frames[str(current_frame)] = point_label

    with open(json_path, "w") as f:
        json.dump(event_frames, f, indent=4)
        

def jump_to_frame(current_idx, current_frame, label_indices, frame_total, step):  
    current_idx += step
          
    if current_idx > len(label_indices):
        print("No more events of interest.")
        return len(label_indices) + 1, frame_total
    if current_idx <= 0:
        print("No previous event of interest.")
        return 0, 0

    
    current_frame = max(label_indices[current_idx-1], 0)
    return current_idx, current_frame

# Main loop
while True:
    # Clamp to valid range
    current_frame = max(0, min(current_frame, frame_total - 1))
    cap.set(cv2.CAP_PROP_POS_FRAMES, current_frame)
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read frame.")
        break

    # Show the frame
    if os.path.exists(json_path):
        with open(json_path, "r") as f:
            event_data = json.load(f)
    else:
        event_data = {}

    event = event_data.get(str(current_frame), None)
    label = event if event else ""
    cv2.putText(frame, f"Frame: {current_frame}  Event: {label}", (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow("Frame Navigator", frame)

    key = cv2.waitKey(0) & 0xFF
    if key == ord('p'):  # p → Annotate point
        print(f"Labeling frame {current_frame}...")
        point_input = input("Enter point label (shortcut or full name, Enter to skip): ").strip()
        
        if not point_input:
            pass
        else:
            point_label = point_map.get(point_input, point_input)

            save_annotation(current_frame, point_label)
            print(f"✅ Label saved for frame {current_frame}: {point_label}")
            print("------")

    elif key == ord(' '): # spacebar → stroke annotation
        print(f"Labeling frame {current_frame}...")

        # Stroke input
        stroke_input = input("Enter shot label (shortcut or full name, Enter to skip): ").strip()
        stroke_label = stroke_map.get(stroke_input, stroke_input) if stroke_input else ""

        # Lean input
        body_pos_input = input("Enter lean information (or press Enter to skip): ").strip()
        body_pos_label = body_map.get(body_pos_input, body_pos_input) if body_pos_input else ""

        # Feet input
        leg_info_input = input("Enter leg information (or press Enter to skip): ").strip()
        leg_info_label = leg_map.get(leg_info_input, leg_info_input) if leg_info_input else ""

        # Combine parts
        parts = [label for label in [stroke_label, body_pos_label, leg_info_label] if label]
        final_label = " ".join(parts)

        if final_label:              
            save_annotation(current_frame, final_label)
            print(f"✅ Label saved for frame {current_frame}: {final_label}")
        else:
            print("⚠️ No label entered, skipping.")

        print("------")


    elif key == ord('d'):  # Next frame
        current_frame += 1

    elif key == ord('a'):  # Previous frame
        current_frame -= 1

    elif key == ord('s'):  # Skip forward 10 frames
        current_frame = min(current_frame + 10, frame_total - 1)

    elif key == ord('w'):  # Skip back 10 frames
        current_frame = max(current_frame - 10, 0)

    elif key == ord('c'):  # Jump to frame before next label of interest
        current_idx, current_frame = jump_to_frame(current_idx, current_frame, label_indices, frame_total, 1)
        print(f"Jumped to frame {current_frame} before label #{current_idx}")                
            
    elif key == ord('x'):  # Jump to previous before next label of interest
        current_idx, current_frame = jump_to_frame(current_idx, current_frame, label_indices, frame_total, -1)
        print(f"Jumped to frame {current_frame} before label #{current_idx}")   

    elif key == 27:
        break

cap.release()
cv2.destroyAllWindows()
