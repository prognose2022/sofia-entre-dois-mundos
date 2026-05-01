import time

def auto_save_loop(get_content, save):
    """
    Loops indefinitely, checking for content changes and saving when a change is detected.
    The delay is set to 1 second (1segundos).
    """
    last = None

    while True:
        content = get_content()

        if content != last:
            time.sleep(1)
            save(content)
            last = content
