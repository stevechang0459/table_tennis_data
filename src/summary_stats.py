import json
from collections import Counter
import itertools

# === CONFIGURATION ===
directory = "test"
INCLUDE_LEAN_AND_LEGS = True

if directory == "train":
    subdirectory = "game_"
    videos = 5
else:
    subdirectory = "test_"
    videos = 7

# === DEFINE LABEL COMPONENTS ===
openTT_labels = ["bounce", "net", "empty_event"]
sides = ["left", "right"]
hands = ["forehand", "backhand"]
techniques = ["block", "chop", "flick", "lob", "loop", "push", "serve", "smash"]
rally_endings = ["double_bounce", "miss_on_own_side", "_net", "not_hitting_ball", "_out", "winner"]

# === AGGREGATE COUNTS ACROSS VIDEOS ===
aggregated_counts_by_video = {}

for video in range(1, videos + 1):
    with open(f"../data/raw/game_data/{directory}/{subdirectory}{video}.json", "r") as f:
        data = json.load(f)

    labels = list(data.values())
    counts = Counter(labels)

    # Aggregate only by stroke part (ignore lean/foot)
    aggregated = Counter()
    for label, count in counts.items():
        base_part = label.split(" ")[0]
        aggregated[base_part] += count

    aggregated_counts_by_video[video] = aggregated

# === BUILD LIST OF ALL UNIQUE STROKES ===
all_strokes = sorted(set(itertools.product(sides, hands, techniques)))
stroke_keys = ["_".join(x) for x in all_strokes]

# === PRINT TABLE 1: PER-STROKE ACROSS VIDEOS ===
print("\\textbf{Stroke} & " + " & ".join([f"\\textbf{{Video {i}}}" for i in range(1, videos + 1)]) + " & \\textbf{Total} \\\\")
print("\\midrule")

for technique in techniques:
    # Group strokes by technique
    for side in sides:
        for hand in hands:
            stroke_name = f"{side}_{hand}_{technique}"
            counts_per_video = [aggregated_counts_by_video[v].get(stroke_name, 0) for v in range(1, videos + 1)]
            total = sum(counts_per_video)
            row = " & ".join(str(c) if c != 0 else "0" for c in counts_per_video)
            stroke_name = stroke_name.replace("_", "\_")
            print(f"{stroke_name:<25} & {row} & {total} \\\\")
    print("\\hline")

# === PRINT TABLE 2: DETAILED FREQUENCIES (FOR A SINGLE VIDEO) ===
video_to_print = 6  # Change this if you want a different video’s details

with open(f"../data/raw/game_data/{directory}/{subdirectory}{video_to_print}.json", "r") as f:
    data = json.load(f)

detailed_counts = Counter(data.values())
sorted_detailed = dict(sorted(detailed_counts.items(), key=lambda x: x[1], reverse=True))

print(f"# {subdirectory}{video_to_print}")
print("\n ### Stroke annotations")
print("\n | Stroke | Frequency |")
print("|--------|-----------|")
for label, count in sorted_detailed.items():
    should_print = True
    
    for openTT_label in openTT_labels:
        if openTT_label in label:
            should_print = False
        

    for rally_ending in rally_endings:
        if rally_ending in label:
            should_print = False

    if should_print:
        print(f"| {label} | {count} |")
        

print("\n ### Rally-ending annotations")
print("\n | Ending | Frequency |")
print("|--------|-----------|")
for label, count in sorted_detailed.items():
    should_print = False

    for rally_ending in rally_endings:
        if rally_ending in label:
            should_print = True

    if should_print:
        print(f"| {label} | {count} |")
        