# Record wall (test)

`record-wall-test.html` is a still picture of a record store wall with the jukebox's own albums. Nothing links to it yet.

1. `pip install bpy`, then `W=1920 SPP=110 python3 scene.py` renders the shop in Blender twice (paths are `/tmp/wall`): `A.exr` with black sleeves, `B.exr` with 80% white ones, plus `quads.json`, the sleeve corners on screen. About 11 minutes per picture on 2 cores.
2. `enc.py` saves them as `room.webp` (A) and `light.webp` (B − A), as light^(1/2.6), full scale 1.5. (Its card patch step needs `A1/B1/A2/B2.exr`; drop that loop after a fresh render.)
3. `wear.py` makes `wear.webp`: scuffed edges (red), ring wear and scratches (green), spine crease (blue), four variants.
4. The page draws `room + cover × light` in WebGL, then the film look and grain.
