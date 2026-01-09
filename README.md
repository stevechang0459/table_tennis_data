# Table Tennis Data
[[Paper]](https://arxiv.org/abs/2512.19327)

Welcome to the ExtendedOpenTTGames repository. This repository contains our extension of the original OpenTTGames dataset, along with the original ball-position annotations (which remain unchanged). It also includes the code used to annotate video frames, should you wish to modify or extend it. Additionally, we provide scripts for generating dataset summaries and statistics.

### Annotations

The original OpenTTGames dataset includes information about ball bounces and net hits in table tennis recordings. This dataset expands on this by adding annotations of `stroke information` and `rally endings`. Each event is annotated on a single frame and saved to a JSON file. Each event is annotated on a single frame and stored in a JSON file, where the key represents the frame number and the value corresponds to the annotation label, as seen below:

```json
{
    "44": "bounce",
    "58": "left_forehand_lob right_leaning both_feet_planted",
    "98": "net",
    ...
}
```

The corresponding videos are full-HD and captured from a side view with a static camera at 120 fps. The position of the camera does vary slightly across videos. The umpire is always visible while the players may exit the frame at times. However, **test_3** and **test_7** each feature one left-handed player, while **test_5** includes two left-handed players.

The dataset contains a total of 12 JSON files:
* 5 JSON files corresponding to the 5 training videos
* 7 JSON files corresponding to the 7 test videos

### Disclaimer
Despite this high frame rate the exact frame where of an event is sometimes not captured. In these cases two frames can be considered. The one before and the one after. In this project, the frame after was chosen. 

## Stroketype
The stroketype annotations consists of three parts, `technique`, `lean-information`, and `feet-information`. 

These three parts are seperated by space in the final label like: `technique lean-information feet-information`.

### Technique
The techniques are separated into the following techniques. 

- `serve`
- `Loop`
- `Block`
- `Push`
- `Flick`
- `Lob`

The stroketype is prefixed with what side of the table they took place and if it was a forehand or a backhand. 

An example is: `left_forehand_serve`

### Lean information
Indicates whether the striking player’s weight is shifted significantly in a particular direction at the moment of ball contact.

The lean information is separated into the labels. 

- `back_heavy`
- `front_heavy`
- `right_leaning`
- `left_leaning`
- `neutral`
- `unknown`

### Feet information
The feet information is supposed to denote wheather the feet are liftet from the ground or not when making contact with the ball. 

The feet information is separated into the labels. 

- `both_feet_planted`
- `both_feet_lifted`
- `right_foot_lifted`
- `left_foot_lifted`
- `unknown`

The following rules were used when labelling feet information:
* If only the toes or the heel is in contact with the ground, the foot labelled as being planted.
* If only a little part of the shoe is touching the ground, like the very point of the shoe, the foot is labelled as being liftet.
* If the foot is not visible but the leg can be seen moving, the foot is labelled as being liftet.
* If it can't been determined from the foot itself or the leg, the `unknown` label is used.

## Rally endings
Rally endings denote how a point was won. 

Each rally-ending is prefixed with what **player caused the ending**. So if the player on the left hit a winner or misses the table, the label would be prefixed with `left`.

The rally endings are separated into the following categories.

- `net`: The player hits their own side of the table or the net.
- `not_hitting_ball`: The recieving player swings for the ball but fails to make contact.
- `winner`: The player hits a shot, which the opponent cannot reach.
- `double_bounce`: The ball bounces twice on the opponent’s side before they can return it.
- `out`: When the player misses the table on the opponents side of the table.
- `miss_on_own_side`: When the ball dips below the table on the striking player's own side of the table.

The exact frame where the point ends is a less clear-cut than the other events mentioned before. Below is listed the rules followed when annotating rally endings.

- `net`: When the ball has been caught by the net or hits the same side of the table as the striking player is on. 
- `not_hitting_ball`: When the ball has passed the striking player's racket. 
- `winner`: When the ball has become unreachable for the recieving player. This can also happen when the ball hits the player.
- `out`: When the ball has fully passed the table, either 100% below the side edges or 100% past the back line’s x-coordinate.
- `miss_on_own_side`: When the ball 100% dips below the table on the striking player’s own side.

### Net hits
There are multiple outcomes from the player hits the net and the following rules have been applied when annotating this.
- Net -> Out: If the ball hits the net and then exits the table, it is labeled `out` or `miss_on_own_side` when it leaves the table, depending on what side it exits.
- Net -> Own side of table: If it is clear that the ball will land on the striking player’s own side after hitting the net, it is labeled `net` when hitting the net.
- Net -> Successful Return: If the ball hits the net but still lands on the opponent’s side, the rally continues and no rally-ending label is applied.

### Out (Special case)
There is one case where a ball is marked as out, before any of the above mentioned rules have benn satisfied. When the ball flew high up, and it was opviously going out, but the ball could not be seen moving past the table. Here, it was annotated as out just before leave the frame. 

### miss_on_own_side (Special case)
When the ball hits the edge of the racket and flying off to the side, the rally ending is labelled a few frames after making contact with the ball. 

## Getting started
To download all of the videos, execute the `download_videos.sh` file by running the following commands:

* chmod +x download_videos.sh
* bash download_videos.sh

This will download the videos to the following folder structure:

```plaintext
Tree
├── test
│   ├── test_1.mp4
│   ├── test_2.mp4
│   ├── test_3.mp4
│   ├── test_4.mp4
│   ├── test_5.mp4
│   ├── test_6.mp4
│   └── test_7.mp4
└── training
    ├── game_1.mp4
    ├── game_2.mp4
    ├── game_3.mp4
    ├── game_4.mp4
    └── game_5.mp4
```

### Inspecting annotations
You can inspect the labeled data by running the script `view_labels.py`.

```code
video = "test_1"
LABEL_TO_SHOW = "left_net"
PRECEEDING_FRAMES = 30
EXCEEDING_FRAMES = 5
```

Depending on what label and in which video you want to inspect them, change the `video` and `LABEL_TO_SHOW`variables. You can also control how many frames that should be played around the label that should be played by tuning `PRECEEDING_FRAMES` and `EXCEEDING_FRAMES`.

#### Controls

* a: Show previous label
* d: Show next label


### Updating annotations
You can update or add annotations with the script `annotate.py`. Update the following variables to get started:
```code
video = "test_1"
LABEL_TO_SHOW = "left_net"
```

#### controls
* a: Show next frame
* d: Show previos frame
* s: Jump ten frames forward
* w: Jump ten frames back
* c: Jump to the next frame that contains a label of interest
* x: Jump to the previous frame that contains a label of interest

The following controls will prompt you the label. Either use a predefined label, found in `maps.py` or type your own label. 
* p: Annotate point
* spacebar: Annotate stroke

## License

This dataset comes **"as is"**, without express or implied warranty.  
The **Extended OpenTTGames Dataset** is licensed under a  
[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/).

## Reference

* [R Voeikov, et al. "TTNet: Real-time temporal and spatial video analysis of table tennis" (CVPR 2020)](https://arxiv.org/pdf/2004.09927.pdf)