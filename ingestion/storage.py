import json
from pathlib import Path


def save_json(data, filename):

    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    file_path = output_dir / filename

    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)

    print(f"Data saved: {file_path}")