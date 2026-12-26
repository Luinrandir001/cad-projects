
from build123d import (
    BuildPart,
    BuildSketch,
    Plane,
    Rectangle,
    Circle,
    Locations,
    Mode,
    extrude,
    fillet,
    chamfer,
    Axis,
)


def create_model(
    length: float = 80,
    width: float = 50,
    thickness: float = 5,
    hole_diameter: float = 6,
    hole_offset_x: float = 10,
    hole_offset_y: float = 10,
    corner_radius: float = 3,
    edge_chamfer: float = 0.5,
):
    """Creates a mounting plate with four holes."""

    hole_positions = [
        (-length / 2 + hole_offset_x, -width / 2 + hole_offset_y),
        ( length / 2 - hole_offset_x, -width / 2 + hole_offset_y),
        (-length / 2 + hole_offset_x,  width / 2 - hole_offset_y),
        ( length / 2 - hole_offset_x,  width / 2 - hole_offset_y),
    ]

    with BuildPart() as plate:

        # Create base sketch
        with BuildSketch(Plane.XY):
            Rectangle(length, width)

        extrude(amount=thickness)

        # Create mounting holes
        with BuildSketch(Plane.XY):
            with Locations(*hole_positions):
                Circle(hole_diameter / 2)

        extrude(amount=thickness, mode=Mode.SUBTRACT)

        # Round vertical outer corners
        vertical_edges = plate.edges().filter_by(Axis.Z)
        outer_vertical_edges = [
            edge for edge in vertical_edges
            if abs(edge.center().X) > length / 2 - 0.01
            and abs(edge.center().Y) > width / 2 - 0.01
        ]

        fillet(outer_vertical_edges, radius=corner_radius)

        # Chamfer top perimeter edges
        top_edges = plate.edges().group_by(Axis.Z)[-1]
        chamfer(top_edges, length=edge_chamfer)

    return plate.part
