DEFAULT_VOLUME = 50


def play(title):
    return f"Playing {title}"


class VideoPlayer:

    def __init__(self, resolution):
        self.resolution = resolution
