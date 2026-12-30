# Automatically use XWayland on Linux Wayland
# otherwise origin is translated to the wrong coordinates
import os
if os.environ.get("WAYLAND_DISPLAY") and os.environ.get("DISPLAY"):
    os.environ.pop("WAYLAND_DISPLAY", None)

from raylib import *
from pyray import *
WINDOW_WIDTH, WINDOW_HEIGHT = 1280, 720
BALL_XVELOCITY = 300
BALL_YVELOCITY = 400
WALL_THICKNESS = 20
FPS = 200
HIT_SCORE_REWARD = 10
MISS_SCORE_REWARD = 1
TRACKING_SCORE_RATE = 0.25