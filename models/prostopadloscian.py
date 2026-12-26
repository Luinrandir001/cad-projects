
from build123d import Box


def create_model(
    length: float = 20,
    width: float = 30,
    height: float = 10,
):
    """Tworzy parametryczny prostopadłościan."""

    return Box(length, width, height)
