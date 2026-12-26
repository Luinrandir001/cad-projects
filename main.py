
from pathlib import Path

from build123d import export_step, export_stl
from ocp_vscode import show

from models.mounting_plate import create_model


# Model parameters (mm)
PARAMETERS = {
    "length": 80,
    "width": 50,
    "thickness": 5,
}

# Build model
part = create_model(**PARAMETERS)

# Display model
show(part)

# Export directory
EXPORT_DIR = Path("exports")
EXPORT_DIR.mkdir(exist_ok=True)

# Export CAD files
export_step(part, EXPORT_DIR / "mounting_plate.step")
export_stl(part, EXPORT_DIR / "mounting_plate.stl")

print(f"Volume: {part.volume:.2f} mm3")
print(f"Parameters: {PARAMETERS}")
print(f"Exports saved to: {EXPORT_DIR.resolve()}")
