# Demo video script (about 2 minutes)

Read one block per slide; the same lines are in each slide's speaker notes. Total about 116 seconds at a relaxed pace.

## Slide 1 · One scan is all we need  (~10 s)

What if one electron scan were enough? Every scan damages a fragile film, so we rebuild the film and find its defects from just one.

## Slide 2 · SPARE: see the defect, spare the film  (~10 s)

The challenge: pick your scans, return a clean image and the defect locations, and get scored on all of it. Every extra scan costs points.

## Slide 3 · What we're up against  (~10 s)

And the scans are rough. Pattern 2 is close to static, and more than a quarter of its pixels are stuck at black or white.

## Slide 4 · How a run is scored  (~11 s)

Scoring is the key. With the same code, one 500 volt scan scored 93, and a second scan cost us 14 points. So we aimed for a single scan.

## Slide 5 · Our pipeline in three steps  (~8 s)

Our pipeline has three steps: denoise, find what breaks the pattern, then undo the clipping. Let's start with Pattern 1.

## Slide 6 · Pattern 1: learn the lines, keep the rest  (~12 s)

Pattern 1 is a regular grating, so its lines are just a few peaks in the spectrum. Keep the peaks, keep the leftover near the defect, and one scan reaches 0.99 SSIM.

## Slide 7 · Pattern 2: average along the lines  (~11 s)

Pattern 2's lines run along the scan, so each pixel averages look-alike patches along its line. Then we undo the clipping and flatten empty areas but keep the edges.

## Slide 8 · Finding defects: what breaks the line  (~11 s)

For defects, a running median along each row is the clean film. Anything small and dark that breaks it is a defect. From one scan we find all four.

## Slide 9 · Results  (~11 s)

We changed one thing per run. One scan instead of two gained 14 points, and undoing the clipping 2.3. Final: 93.44 and 80.53, each from a single scan.

## Slide 10 · What we learned  (~13 s)

What we learned: one scan beats two, the reference is the clean film, and small controlled tests beat guessing. We didn't train on the public scans, because that would use frames we never declared.

## Slide 11 · Code and how to run it  (~5 s)

It's all on GitHub: one run.py per pattern, numpy only, on a CPU.

## Slide 12 · Thanks!  (~4 s)

One scan, a clean film, every defect found. Thank you!

## Recording tips

- Record in Slide Show mode at 1920×1080 so text and images stay sharp.
- Hold slides 7, 8 and 9 a beat longer so viewers can read the images and the chart.
- PowerPoint: Record → Export → Create a Video → Full HD (1080p).
