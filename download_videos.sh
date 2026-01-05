#!/bin/bash
mkdir -p ./videos/train
mkdir -p ./videos/test

# Train videos
curl -L "https://lab.osai.ai/datasets/openttgames/data/game_1.mp4" -o "videos/train/game_1.mp4"
curl -L "https://lab.osai.ai/datasets/openttgames/data/game_2.mp4" -o "videos/train/game_2.mp4"
curl -L "https://lab.osai.ai/datasets/openttgames/data/game_3.mp4" -o "videos/train/game_3.mp4"
curl -L "https://lab.osai.ai/datasets/openttgames/data/game_4.mp4" -o "videos/train/game_4.mp4"
curl -L "https://lab.osai.ai/datasets/openttgames/data/game_5.mp4" -o "videos/train/game_5.mp4"

# Test videos
curl -L "https://lab.osai.ai/datasets/openttgames/data/test_1.mp4" -o "videos/test/test_1.mp4"
curl -L "https://lab.osai.ai/datasets/openttgames/data/test_2.mp4" -o "videos/test/test_2.mp4"
curl -L "https://lab.osai.ai/datasets/openttgames/data/test_3.mp4" -o "videos/test/test_3.mp4"
curl -L "https://lab.osai.ai/datasets/openttgames/data/test_4.mp4" -o "videos/test/test_4.mp4"
curl -L "https://lab.osai.ai/datasets/openttgames/data/test_5.mp4" -o "videos/test/test_5.mp4"
curl -L "https://lab.osai.ai/datasets/openttgames/data/test_6.mp4" -o "videos/test/test_6.mp4"
curl -L "https://lab.osai.ai/datasets/openttgames/data/test_7.mp4" -o "videos/test/test_7.mp4"