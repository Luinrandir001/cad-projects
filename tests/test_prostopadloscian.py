
from models.prostopadloscian import create_model


def test_default_dimensions():
    part = create_model()

    assert abs(part.volume - 6000) < 0.001


def test_custom_dimensions():
    part = create_model(
        length=40,
        width=30,
        height=15,
    )

    assert abs(part.volume - 18000) < 0.001


def test_volume_scaling():
    part1 = create_model(10, 10, 10)
    part2 = create_model(20, 20, 20)

    assert abs(part2.volume / part1.volume - 8) < 0.001
