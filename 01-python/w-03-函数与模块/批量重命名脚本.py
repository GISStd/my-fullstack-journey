from pathlib import Path

folder = Path("photos")
for i, f in enumerate(sorted(folder.glob("*.jpg")), 1):
    new = folder / f"photo_{i:03d}.jpg"
    f.rename(new)
    print(f"{f.name} -> {new.name}")

