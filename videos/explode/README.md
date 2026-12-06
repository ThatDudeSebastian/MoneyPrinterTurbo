# explode/: animated exploded views from CAD, rendered in Blender

![draft contact sheet](docs/coffee_machine_contact.jpg)

*Draft (¼ resolution, 16 samples) of the demo plan. Left to right, top to bottom:
lid off, carafe out, head up, filter out, housing turns see-through, tank back,
hot plate up, water tube and heating element forward. Full-resolution frame: [docs/coffee_machine_still.jpg](docs/coffee_machine_still.jpg).*

For the briefs that need to show what is *inside* a thing (coffee machine, hair
dryer, dental turbine, camera): Manim draws the physics, this shows the hardware.
Both end up in the same `mux.sh`.

```
NX / any CAD ──STEP AP242──▶ step2glb.py ──GLB──▶ explode.py + plan.json ──▶ PNG / MP4
                 (names,       (CadQuery:         (Blender as a Python
                  colours,      tessellate,        module: materials, lights,
                  tree)         keep names)        camera, cue-anchored keys)
```

## Files

| File | What it does | Runs in |
|---|---|---|
| `step2glb.py` | STEP assembly → GLB, part names and colours kept, tessellation set by `--tol`/`--ang` | `.cqvenv` (CadQuery) |
| `plan.py` | loads and validates a plan: time order, `cue:N` anchors, name patterns, offsets | stdlib, tested in `../tests/` |
| `explode.py` | builds the scene and renders: `--check`, `--still T`, `--contact N`, `--render` | `.bvenv` (`bpy`) |
| `cad/` | the model library: one CadQuery builder per model, shared helpers in `cad/common.py` | `.cqvenv` |
| `build_models.py` | builds + **checks** every model, writes `models/generated/<name>.step` and `.glb` | `.cqvenv` |
| `plans/<model>.json` | one explosion plan per model | |

## The model library

![every model, exploded - draft renders](docs/model_gallery.jpg)

*Top: coffee machine, desk fan, hair dryer, 120 mm PC fan, PC case, dental turbine,
6205 bearing. Bottom: planetary gear, ergometer drivetrain, beam profiles, FEM
bracket, NACA sections, resilient vs monobloc wheel, lens. Drafts at ⅓ resolution.*

| Model | Brief | Parts | What is real, what is assumed |
|---|---|---|---|
| `coffee_machine` | 08 | 12 | schematic; hollow housings, riser through cut holes, water tube + separate heating element |
| `desk_fan` | fan video | 15 | schematic 300 mm fan; motor internals, two domed wire guards either side of the blade plane |
| `hair_dryer` | 11 | 11 | schematic; split half-shells, mica cross + swept heater coil, axial impeller |
| `handle_motor_dryer` | 11 | 31 | **principle model** of the motor-in-the-handle / ring-head architecture (filter, impeller, diffuser, motor, silencers, board, two heater stages, thermistor, fuses, annular slot, magnetic attachment). Generic shape, not a copy of any product; all dimensions assumed |
| `pc_fan_120` | 09 | 11 | 120×120×25, **105 mm hole pattern** (standard); blades/pitch typical, not a product |
| `pc_case` | 09 | 13 | proportions only, for the airflow layout |
| `turbine_handpiece` | 10 | 15 | plausible scale (11 mm head, 7 mm wheel, 1.6 mm bur); bucket shape and type to verify |
| `bearing_6205` | 04 | 14 | **6205 main dimensions** (25/52/15), 9 × 7.938 mm balls, 52 % osculation; cage/seals simplified |
| `planetary` | 04 | 11 | m 1.5, 18/18/54, **real involutes**: meshing proven by the overlap check |
| `ergometer` | 01 | 12 | schematic; 9:1 belt step-up, generator magnets on the flywheel |
| `tm_profiles` | 12 | 4 | IPE 200 matches the table (**A 28.48 cm², I 1943 cm⁴**, from the CAD face); channel is UPN-like, not UPN |
| `fem_bracket` | 13 | 2 | sharp vs 5 mm fillet re-entrant corner |
| `naca_sections` | 06 | 3 | **NACA 4-digit equations** (2412, 0012); twisted blade is a 4-digit stand-in, not 65-series/CDA |
| `wheels` | 14 | 5 | **schematic principle only**; 920 mm diameter is an assumption to verify |
| `lens` | Leica | 11 | **illustrative prescription, not a real design**; drop real patent data into `cad/optics.py` |

"Schematic" means: plausible proportions, every part the video explains is a
separate body, and nothing goes on screen as a number until the real object is
measured.

### What the checks catch

`build_models.py` refuses a model whose parts are invalid, empty, or overlap
without being declared as touching (`model.allow(a, b)` for press fits, cemented
lenses, and the like). Building this library, the check found and stopped:
the fan motor mirrored in front of the blades (a sign error, 10 overlaps), rubber
blocks poking 1.3 mm into the wheel tyre at their corners, a belt polygon cutting
into its pulleys, PC fan blade tips touching the frame, a spacer ring running
through the iris. The meshing gears are the clearest demonstration: at the right
phase the overlap is 0 mm³, half a tooth off it is 85 mm³.

```sh
python build_models.py --list            # what exists
python build_models.py lens wheels       # build some
python build_models.py --check-only      # what CI runs
python -m cad.structures                 # section properties from the CAD
python -m cad.optics                     # edge thickness of every lens element
```

## Setup: two venvs, like Manim

Neither belongs in the project venv; both are large and would pollute `uv.lock`.

```sh
uv venv .cqvenv --python 3.12 && uv pip install --python .cqvenv cadquery   # STEP reader
uv venv .bvenv  --python 3.11 && uv pip install --python .bvenv  bpy        # Blender 5.x as a module
```

`bpy` pins the Python version Blender itself ships with (3.11 for Blender 5.0).
On a headless Linux box Cycles needs nothing extra. EEVEE and Workbench
need `libegl1 libgl1`. Verified on Linux with Blender 5.0.1 and CadQuery 2.8.

```sh
make models                # every CAD model -> models/generated/ (about 5 min)
make explode-demo          # coffee machine: build -> check -> draft contact sheet
make explode PLAN=plans/x.json ARGS="--still 4.5"
```

## Getting models out of NX

1. **File → Export → STEP**, protocol **AP242** (AP214 also works). Tick *assembly
   structure* and *colours*. Export the **assembly**, not single parts.
2. **Name components** in the assembly navigator: the names you see there are
   the names the plan uses (`water_tank`, not `_MODEL_7`). Renaming in NX is
   cheaper than writing patterns against generated names.
3. `python step2glb.py model.step` prints the tree it found. Copy names from there into the plan.
4. Model internal parts you want to show **as separate bodies/components**. A
   single body with features cannot explode.

### "High resolution" is mostly not polygons

| Lever | Where | Effect |
|---|---|---|
| Real materials | plan `materials` (steel, glass, rubber …) | biggest single step from "CAD screenshot" to "product shot" |
| Edge rounding | automatic: Cycles bevel shader, 0.6 mm | hard CAD edges catch a highlight like real parts. **Model real fillets anyway** where they are visible and larger than ~1 mm |
| Light | automatic: three large area lights sized to the model | soft reflections on curved faces |
| Tessellation | `step2glb.py --ang 0.05` | only needed when small radii look faceted. Lower `--ang` before `--tol` |
| Samples | plan `samples` / `--samples` | noise. Denoising is on; 64 is usually enough |

Don't use *shade smooth* or *merge by distance* on imported CAD in Blender.
The GLB carries per-face normals that keep CAD edges crisp; both operations destroy them.

## Where models come from, and the licence question

| Source | For | Watch out |
|---|---|---|
| **Your own NX model** | everything here: you own it outright | time; see "fast modelling" below |
| Manufacturer CAD (SKF, Schaeffler, Festo, McMaster-Carr …) | standard parts: bearings, screws, valves | usually free, but check the terms for publishing renders |
| GrabCAD / Printables / Sketchfab | finished consumer objects | **check every licence.** A monetised YouTube video is commercial use, so "CC BY-NC" or "personal use only" is **not** allowed. "CC BY" is fine with credit in the description |
| 3D scan / photogrammetry | outer shells | gives a surface, not separate parts. Useless for an explosion, fine as a reference to model against |

**Leica (and any branded product):** there is no public CAD of the bodies. The
honest, strong route for the camera idea is the **lenses**. Lens patents publish
the full optical prescription (radii, thicknesses, glass types, spacings). An
exploded lens built from a patent is accurate, original and verifiable, and no
model download can match it. Logos and trade dress: show the product for
commentary, but don't make the brand look like it endorses the video.

### Fast modelling, still high quality

- Model only what the video explains. Brief 08 needs 11 parts, not 140.
- Measure the real object (calipers, photos with a scale). Proportions are what viewers recognise.
- Fillet every visible outer edge in NX (1–3 mm). It is the cheapest realism there is.
- Fake what is not visible: a thick solid disc reads as a hot plate if its material is right.
- Standard parts from manufacturer CAD, not modelled by hand.

## Render budget (measured)

| Setting | Here (4 CPU cores, no GPU) | Note |
|---|---|---|
| Draft contact sheet, ¼ res, 16 samples, 8 frames | ≈ 13 s | the loop to iterate on, like `manim -s` |
| Full frame, 1080×1920, 64 samples, Cycles CPU | **≈ 60 s per frame** | |
| Full demo animation (10.5 s × 30 fps = 316 frames), CPU | ≈ 5 h | use a GPU |
| Same, Workbench at ¼ res | 76 s | pipeline test only, no materials |

`explode.py` picks a GPU automatically (OptiX → CUDA → HIP → oneAPI → Metal) and
falls back to CPU (`--device CPU|GPU` to force one). On an RTX-class card expect
seconds per frame. **Render at 30 fps:** slow mechanical moves gain nothing from
60, and it halves the time. Manim parts can stay at 60 (PLAYBOOK §2), because ffmpeg
can mix both rates.

## Plans

```json
{"at": "cue:12", "parts": ["housing*"], "ghost": 0.15, "dur": 1.0}
{"at": 7.2, "parts": ["hot_plate"], "move": [0, 0, 1], "dist": 0.22}
```

`at` takes seconds or `cue:N`. Anchor to the narration cue, like the Manim scenes,
and a re-narration moves the explosion with it. `dist` is a fraction of the
model's largest dimension. Blender axes: **Z up**, −Y towards the default
camera side. Moves accumulate, steps must be in time order, and a node and its
own child cannot both be in a plan. `plan.py` rejects all three. `--check` also
warns about parts that still overlap at the end, or that sank below the floor.

## Not done yet (deliberately)

- **Labels and arrows** belong in Manim (`--transparent` render) composited over
  this with ffmpeg `overlay`. Keeping text out of Blender keeps one typography.
- **Cutaways** (a section plane through a housing) are the next tool after ghosting.
  They need a boolean or a shader clip per part.
- The models are schematics (table above), **not** references: measure the real
  object before a dimension is said or shown.
