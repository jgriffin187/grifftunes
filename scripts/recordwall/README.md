# Record wall screensaver

Settings → Screen → Record wall. `recordwall.js` draws it; the hooks in `index.html` are the `RW` / `rw*` block above `showGallery()`. sw.js keeps the pictures in `recordwall/` for good, so a new render needs new file names (`room3.webp`, `wall3.json`…).

1. `pip install bpy`, then in `/tmp/wall`: `W=2112 SPP=72 P=ABE Q=quads2.json python3 scene.py`. Blender renders the shop three times: `wA.exr` black sleeves, `wB.exr` 80% white sleeves, `wE.exr` empty shelves (E must come last: it hides the sleeves). About 9 minutes each on 2 cores. The picture is 10% wider than the screen so the view can drift. `quads2.json` has the camera and every sleeve's place in 3D.
2. `python3 enc.py w` writes `recordwall/room2.webp` (A), `light2.webp` (B − A), `empty2.webp` (E) as light^(1/2.6), full scale 1.5, and `wall.json`.
3. `wear.py` makes `wear.webp`: scuffed edges (red), ring wear and scratches (green), spine crease (blue), four variants.
4. A cover is drawn as `room + cover × light`, so it gets the shop's own shadows and glare. A pulled record is real 3D with the render's camera; it starts with its shelf light and moves to its own.
