"""Game-wide constants."""

SCREEN_WIDTH = 480
SCREEN_HEIGHT = 640
FPS = 60
WINDOW_TITLE = "Dodge Game"

# Upper bound for one frame's elapsed time, so a stalled frame (window drag,
# first frame) does not teleport objects across the screen.
MAX_FRAME_DT = 0.05

PLAYER_WIDTH = 50
PLAYER_HEIGHT = 50
PLAYER_SPEED = 320  # pixels per second
PLAYER_BOTTOM_MARGIN = 20

OBSTACLE_SIZE = 40
OBSTACLE_MIN_SPEED = 200  # pixels per second
OBSTACLE_MAX_SPEED = 350
SPAWN_INTERVAL = 0.6  # seconds between obstacles

TITLE_FONT_SIZE = 64
FONT_SIZE = 36
SMALL_FONT_SIZE = 28

COLOR_BACKGROUND = (20, 24, 36)
COLOR_PLAYER = (80, 200, 120)
COLOR_OBSTACLE = (230, 80, 80)
COLOR_TEXT = (240, 240, 240)
COLOR_HINT = (150, 155, 170)
COLOR_ACCENT = (255, 210, 90)  # titles and highlighted messages
COLOR_OVERLAY = (0, 0, 0, 160)  # RGBA dim layer behind menu text
