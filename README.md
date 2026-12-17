# SPARE starter code

The ZIP contains `run.py` at its root. Extract it, adapt the script for your method, then ZIP the files with `run.py` at the archive root. Upload that source ZIP and declare the exact frame numbers you used.

## Run locally

Install NumPy and pass the path to an extracted input manifest from the Frame Library or the textured practice archive.

```sh
python -m pip install numpy
python run.py --inputs /path/to/inputs.json --output prediction.zip
```

The input directory contains one stack at `frames/<setting>/<field>.npy` for each listed setting and field. The manifest lists the field IDs and frame numbers. During scoring, the worker supplies the manifest and stacks for the frames you declared.

The prediction ZIP contains `submission.json` with frame counts and detected `[x, y]` coordinates for each field. It also contains a float32 reconstruction for each field at `images/<field>.npy`. The starter averages the frames and returns an empty detection list. Replace the baseline and add your defect detector before submitting your method.
