from pathlib import Path

FACES = Path("./faces")
VOICES = Path("./voices")

MAX_ERROR_FRAMES_ACCEPTED = 10
KEY_S = 115
KEY_Q = 113

FACE_TOLERANCE = 0.50

# How many seconds an average person forgets the names is 60
# We adjust it to 30 just for the demonstration
SECONDS_TO_FORGET_LAST_NAME = 15
