
from pathlib import Path

from build123d import *
from ocp_vscode import show

# Parametry modelu (mm)
length = 20
width = 30
height = 10

# Budowanie modelu
part = Box(length, width, height)

# Podgląd 3D
show(part)

# Katalog eksportu
export_dir = Path("exports")
export_dir.mkdir(exist_ok=True)

# Eksport STEP - geometria dokładna
export_step(
    part,
    export_dir / "prostopadloscian.step"
)

# Eksport STL - siatka trójkątów
export_stl(
    part,
    export_dir / "prostopadloscian.stl"
)

print("Eksport zakończony!")
print(f"Objętość: {part.volume:.2f} mm³")
print(f"Pliki zapisane w: {export_dir.resolve()}")
