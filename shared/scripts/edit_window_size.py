from squish import *

def resize_window(window_object, width, height):
    try:
        # Resize the window object
        window_object.resize(width, height)
        return True  # Return True if resizing succeeds
    except Exception as e:
        print(f"Error resizing window: {e}")
        return False  # Return False if resizing fails
