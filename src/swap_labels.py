import json

def swap_labels(data):
    for key, value in data.items():
        if value == "left_double_bounce":
            data[key] = "right_double_bounce"
        elif value == "right_double_bounce":
            data[key] = "left_double_bounce"
    return data


# Train
for i in range(1, 6):
    video = f"game_{i}"
    json_path = f"../data/raw/game_data/train/{video}.json"
    
    print(json_path)
    
    with open(json_path, "r") as f:
        data = json.load(f)
        
    data = swap_labels(data)
    
    with open(json_path, "w") as f:
        json.dump(data, f, indent=4)
        
# Test
for i in range(1, 8):
    video = f"test_{i}"
    json_path = f"../data/raw/game_data/test/{video}.json"
    
    print(json_path)
    
    with open(json_path, "r") as f:
        data = json.load(f)
        
    data = swap_labels(data)
    
    with open(json_path, "w") as f:
        json.dump(data, f, indent=4)
    