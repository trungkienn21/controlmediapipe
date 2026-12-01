from .brightness import che_do_do_sang
from .mouse import mode_mouse
from .screenshot import mode_screenshot
from .volume import mode_volume


HANDLERS = {
    "MOUSE": mode_mouse,
    "VOLUME": mode_volume,
    "BRIGHTNESS": che_do_do_sang,
    "SCREENSHOT": mode_screenshot,
}
