# maps.py

point_map = {
    "e": "empty_event",
    "b": "bounce",
    "n": "net",
    "ln": "left_net",
    "rn": "right_net",
    "lnb": "left_not_hitting_ball",
    "rnb": "right_not_hitting_ball",
    "lw": "left_winner",
    "rw": "right_winner",
    "ld": "left_double_bounce",
    "rd": "right_double_bounce",
    "lo": "left_out",
    "ro": "right_out",
    "lm": "left_miss_on_own_side",
    "rm": "right_miss_on_own_side"
}

stroke_map = {
    "lfb": "left_forehand_block",
    "rfb": "right_forehand_block",
    "lbb": "left_backhand_block",
    "rbb": "right_backhand_block",
    "lfc": "left_forehand_chop",
    "rfc": "right_forehand_chop",
    "lbc": "left_backhand_chop",
    "rbc": "right_backhand_chop",
    "lff": "left_forehand_flick",
    "rff": "right_forehand_flick",
    "lbf": "left_backhand_flick",
    "rbf": "right_backhand_flick",
    "lflo": "left_forehand_lob",
    "rflo": "right_forehand_lob",
    "lblo": "left_backhand_lob",
    "rblo": "right_backhand_lob",
    "lfl": "left_forehand_loop",
    "rfl": "right_forehand_loop",
    "lbl": "left_backhand_loop",
    "rbl": "right_backhand_loop",
    "lfp": "left_forehand_push",
    "rfp": "right_forehand_push",
    "lbp": "left_backhand_push",
    "rbp": "right_backhand_push",
    "lfsv": "left_forehand_serve",
    "rfsv": "right_forehand_serve",
    "lbsv": "left_backhand_serve",
    "rbsv": "right_backhand_serve",
    "lfs": "left_forehand_smash",
    "rfs": "right_forehand_smash",
    "lbs": "left_backhand_smash",
    "rbs": "right_backhand_smash",
}

body_map = {
    "b": "back_heavy",
    "f": "front_heavy",
    "r": "right_leaning",
    "l": "left_leaning",
    "n": "neutral",
    "u": "unknown"
}

leg_map = {
    "b": "both_feet_planted",
    "bl": "both_feet_lifted",
    "r": "right_foot_lifted",
    "l": "left_foot_lifted",
    "u": "unknown"
}