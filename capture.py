import mss
import pygetwindow as gw
from PIL import Image
import ctypes
import platform

# Enable DPI Awareness
try:
    ctypes.windll.user32.SetProcessDPIAware()
except Exception:
    pass

def list_windows():
    """Returns a list of titles of visible windows."""
    if platform.system() == "Windows":
        return [w.title for w in gw.getAllWindows() if w.title and w.visible]
    else:
        # Fallback or other OS implementation if needed
        return []

def capture_window(window_title):
    """Captures the specified window and returns a PIL Image."""
    try:
        window = gw.getWindowsWithTitle(window_title)[0]
        # Activate the window to ensure it's on top
        try:
            window.activate()
        except Exception:
            pass # Sometimes fails if minimized, but worth a try
        
        # Get window bounds
        left, top, width, height = window.left, window.top, window.width, window.height
        print(f"DEBUG: Capturing '{window_title}' -> Left={left}, Top={top}, Width={width}, Height={height}")
        
        # Adjust for potential off-screen coordinates (mss handles this but good to be safe)
        monitor = {"top": int(top), "left": int(left), "width": int(width), "height": int(height)}
        
        with mss.mss() as sct:
            sct_img = sct.grab(monitor)
            img = Image.frombytes("RGB", sct_img.size, sct_img.bgra, "raw", "BGRX")
            return img
    except IndexError:
        print(f"Window '{window_title}' not found.")
        return None
    except Exception as e:
        print(f"Error capturing window: {e}")
        return None
