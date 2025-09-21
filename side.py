def detect_which_side_of_screen(x, frame_width):
    if x < frame_width / 3:
        return "left"
    elif x > 2 * frame_width / 3:
        return "right"
