
from pathlib import Path

from ocp_vscode import show
from build123d import export_step, export_stl

from models.prostopadloscian import create_model


# Parametry modelu (mm)
PARAMETERS = {
    "length": 40,
    "width": 30,
    "height": 15,
}

# Tworzenie bryły
part = create_model(**PARAMETERS)

# Podgląd
show(part)

# Katalog eksportu
EXPORT_DIR = Path("exports")
EXPORT_DIR.mkdir(exist_ok=True)

# Eksport
export_step(part, EXPORT_DIR / "model.step")
export_stl(part, EXPORT_DIR / "model.stl")

print(f"Objętość: {part.volume:.2f} mm³")
print(f"Wymiary: {PARAMETERS}")
print(f"Eksport: {EXPORT_DIR.resolve()}")

