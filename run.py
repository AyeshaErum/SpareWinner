"""Average the declared, pre-aligned frames as a starting point for SPARE."""

import argparse
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

import numpy as np


def run(inputs, output):
    manifest = json.loads(inputs.read_text(encoding="utf-8"))
    counts = {setting: len(slots) for setting, slots in manifest["frame_ids"].items()}
    with ZipFile(output, "x", compression=ZIP_DEFLATED) as archive:
        defects = {}
        for field in manifest["cases"]:
            stacks = [
                np.load(inputs.parent / "frames" / setting / f"{field}.npy", allow_pickle=False)
                for setting in counts
            ]
            reconstruction = np.concatenate(stacks).mean(axis=0, dtype=np.float64).astype(np.float32)
            buffer = BytesIO()
            np.save(buffer, reconstruction, allow_pickle=False)
            archive.writestr(f"images/{field}.npy", buffer.getvalue())
            # Replace this with a detector returning integer [x, y] locations.
            defects[field] = []
        archive.writestr("submission.json", json.dumps({"frames_by_setting": counts, "defects": defects}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    options = parser.parse_args()
    run(options.inputs, options.output)
