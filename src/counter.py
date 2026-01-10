import json

# Initialize
directory = "test"
videos = 5 if directory == "train" else 7
subdirectory = "game_" if directory == "train" else "test_"

# Labels
stroke_labels = ["block", "chop", "flick", "lob", "loop", "push", "serve", "smash"]
lean_labels = ["neutral", "back_heavy", "front_heavy", "right_leaning", "left_leaning"]
leg_labels = ["planted", "airborne", "left_foot_lifted", "right_foot_lifted"]
point_labels = ["_double_bounce", "_miss_on_own_side", "_net", "_not_hitting_ball", "_out", "_winner"]

# Data containers
stroke_counts = {label: [0]*videos for label in stroke_labels}
lean_counts = {label: [0]*videos for label in lean_labels}
leg_counts = {label: [0]*videos for label in leg_labels}
point_counts = {label: [0]*videos for label in point_labels}

# Read JSONs
for i in range(1, videos+1):
    with open(f"../data/raw/game_data/{directory}/{subdirectory}{i}.json", "r") as f:
        data = json.load(f)

    for value in data.values():
        # Strokes
        for label in stroke_labels:
            if label in value:
                stroke_counts[label][i-1] += 1

        # Leans
        for label in lean_labels:
            if label in value:
                lean_counts[label][i-1] += 1

        # Legs
        if "both_feet_planted" in value:
            leg_counts["planted"][i-1] += 1
        elif "both_feet_lifted" in value:
            leg_counts["airborne"][i-1] += 1
        elif "left_foot_lifted" in value:
            leg_counts["left_foot_lifted"][i-1] += 1
        elif "right_foot_lifted" in value:
            leg_counts["right_foot_lifted"][i-1] += 1
            
        # Points
        for label in point_labels:
            if label in value:
                point_counts[label][i-1] += 1

# --- Helper functions ---
def format_row(label, counts):
    total = sum(counts)
    numbers = " & ".join(f"{c:<5}" for c in counts)
    return f"{label:<20} & {numbers} & {total} \\\\"

def section_total(data_dict):
    per_game = [sum(v[i] for v in data_dict.values()) for i in range(videos)]
    total_all = sum(per_game)
    numbers = " & ".join(f"\\textbf{{{n}}}" for n in per_game)
    return f"\\textbf{{Total}} & {numbers} & \\textbf{{{total_all}}} \\\\[6pt]"

# --- Print LaTeX table ---
print("\\textbf{Label} & " + " & ".join([f"\\textbf{{Game {i}}}" for i in range(1, videos+1)]) + " & \\textbf{Total} \\\\ ")
print("\\midrule")

# Strokes section
print("\\multicolumn{7}{l}{\\textbf{Strokes}} \\\\[2pt]")
for label in stroke_labels:
    print(format_row(label.capitalize() + "s", stroke_counts[label]))
print("\\hline")
print("\\textbf{Total (Strokes)} & " + 
      " & ".join([f"\\textbf{{{sum(v[i] for v in stroke_counts.values())}}}" for i in range(videos)]) + 
      f" & \\textbf{{{sum(sum(v) for v in stroke_counts.values())}}} \\\\[6pt]")

# Lean section
print("\\multicolumn{7}{l}{\\textbf{Lean Information}} \\\\[2pt]")
for label in lean_labels:
    print(format_row(label.replace('_', ' ').capitalize(), lean_counts[label]))
print("\\hline")
print("\\textbf{Total (Lean)} & " + 
      " & ".join([f"\\textbf{{{sum(v[i] for v in lean_counts.values())}}}" for i in range(videos)]) + 
      f" & \\textbf{{{sum(sum(v) for v in lean_counts.values())}}} \\\\[6pt]")

# Leg section
print("\\multicolumn{7}{l}{\\textbf{Leg Information}} \\\\[2pt]")
for label in leg_labels:
    print(format_row(label.replace('_', ' ').capitalize(), leg_counts[label]))
print("\\hline")
print("\\textbf{Total (Leg)} & " + 
      " & ".join([f"\\textbf{{{sum(v[i] for v in leg_counts.values())}}}" for i in range(videos)]) + 
      f" & \\textbf{{{sum(sum(v) for v in leg_counts.values())}}} \\\\")

# Point section
for label in point_labels:
    print(format_row(label.replace('_', ' ').capitalize(), point_counts[label]))
print("\\hline")
print("\\textbf{Total } & " + 
      " & ".join([f"\\textbf{{{sum(v[i] for v in point_counts.values())}}}" for i in range(videos)]) + 
      f" & \\textbf{{{sum(sum(v) for v in point_counts.values())}}} \\\\")