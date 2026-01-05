# Bordtennis Data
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
You can update or add annotations with the script `annotate.py`.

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

## Add your files

- [ ] [Create](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#create-a-file) or [upload](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#upload-a-file) files
- [ ] [Add files using the command line](https://docs.gitlab.com/topics/git/add_files/#add-files-to-a-git-repository) or push an existing Git repository with the following command:

```
cd existing_repo
git remote add origin https://lab.compute.dtu.dk/bordtennis/bordtennis-data.git
git branch -M main
git push -uf origin main
```

## Integrate with your tools

- [ ] [Set up project integrations](https://lab.compute.dtu.dk/bordtennis/bordtennis-data/-/settings/integrations)

## Collaborate with your team

- [ ] [Invite team members and collaborators](https://docs.gitlab.com/ee/user/project/members/)
- [ ] [Create a new merge request](https://docs.gitlab.com/ee/user/project/merge_requests/creating_merge_requests.html)
- [ ] [Automatically close issues from merge requests](https://docs.gitlab.com/ee/user/project/issues/managing_issues.html#closing-issues-automatically)
- [ ] [Enable merge request approvals](https://docs.gitlab.com/ee/user/project/merge_requests/approvals/)
- [ ] [Set auto-merge](https://docs.gitlab.com/user/project/merge_requests/auto_merge/)

## Test and Deploy

Use the built-in continuous integration in GitLab.

- [ ] [Get started with GitLab CI/CD](https://docs.gitlab.com/ee/ci/quick_start/)
- [ ] [Analyze your code for known vulnerabilities with Static Application Security Testing (SAST)](https://docs.gitlab.com/ee/user/application_security/sast/)
- [ ] [Deploy to Kubernetes, Amazon EC2, or Amazon ECS using Auto Deploy](https://docs.gitlab.com/ee/topics/autodevops/requirements.html)
- [ ] [Use pull-based deployments for improved Kubernetes management](https://docs.gitlab.com/ee/user/clusters/agent/)
- [ ] [Set up protected environments](https://docs.gitlab.com/ee/ci/environments/protected_environments.html)

***

# Editing this README

When you're ready to make this README your own, just edit this file and use the handy template below (or feel free to structure it however you want - this is just a starting point!). Thanks to [makeareadme.com](https://www.makeareadme.com/) for this template.

## Suggestions for a good README

Every project is different, so consider which of these sections apply to yours. The sections used in the template are suggestions for most open source projects. Also keep in mind that while a README can be too long and detailed, too long is better than too short. If you think your README is too long, consider utilizing another form of documentation rather than cutting out information.

## Name
Choose a self-explaining name for your project.

## Description
Let people know what your project can do specifically. Provide context and add a link to any reference visitors might be unfamiliar with. A list of Features or a Background subsection can also be added here. If there are alternatives to your project, this is a good place to list differentiating factors.

## Badges
On some READMEs, you may see small images that convey metadata, such as whether or not all the tests are passing for the project. You can use Shields to add some to your README. Many services also have instructions for adding a badge.

## Visuals
Depending on what you are making, it can be a good idea to include screenshots or even a video (you'll frequently see GIFs rather than actual videos). Tools like ttygif can help, but check out Asciinema for a more sophisticated method.

## Installation
Within a particular ecosystem, there may be a common way of installing things, such as using Yarn, NuGet, or Homebrew. However, consider the possibility that whoever is reading your README is a novice and would like more guidance. Listing specific steps helps remove ambiguity and gets people to using your project as quickly as possible. If it only runs in a specific context like a particular programming language version or operating system or has dependencies that have to be installed manually, also add a Requirements subsection.

## Usage
Use examples liberally, and show the expected output if you can. It's helpful to have inline the smallest example of usage that you can demonstrate, while providing links to more sophisticated examples if they are too long to reasonably include in the README.

## Support
Tell people where they can go to for help. It can be any combination of an issue tracker, a chat room, an email address, etc.

## Roadmap
If you have ideas for releases in the future, it is a good idea to list them in the README.

## Contributing
State if you are open to contributions and what your requirements are for accepting them.

For people who want to make changes to your project, it's helpful to have some documentation on how to get started. Perhaps there is a script that they should run or some environment variables that they need to set. Make these steps explicit. These instructions could also be useful to your future self.

You can also document commands to lint the code or run tests. These steps help to ensure high code quality and reduce the likelihood that the changes inadvertently break something. Having instructions for running tests is especially helpful if it requires external setup, such as starting a Selenium server for testing in a browser.

## Authors and acknowledgment
Show your appreciation to those who have contributed to the project.

## License

This dataset comes **"as is"**, without express or implied warranty.  
The **Extended OpenTTGames Dataset** is licensed under a  
[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/).

## Project status
If you have run out of energy or time for your project, put a note at the top of the README saying that development has slowed down or stopped completely. Someone may choose to fork your project or volunteer to step in as a maintainer or owner, allowing your project to keep going. You can also make an explicit request for maintainers.
