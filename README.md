# chalkwalk-cars

Twelve cars, none of them a real one, as source text and as glTF. Each is panelled from one hollow skin: doors, bonnet, boot, wings and bumpers
are parts of their own with even gaps, over an interior with seats, dials and a steering wheel, and wheels with brakes and suspension behind them.
They were made for the racing game Cold Intake.

| | Car | Length x width x height, without wheels | Parts | Triangles |
|---|---|---|---|---|
| <img src="docs/images/coupe.jpg" alt="coupe" width="320"> | `coupe` | 4.34 x 2.12 x 1.19 m | 62 | 89,000 |
| <img src="docs/images/fastback.jpg" alt="fastback" width="320"> | `fastback` | 4.67 x 2.21 x 1.44 m | 63 | 76,000 |
| <img src="docs/images/formula.jpg" alt="formula" width="320"> | `formula` | 5.11 x 1.53 x 1.02 m | 44 | 48,000 |
| <img src="docs/images/gt.jpg" alt="gt" width="320"> | `gt` | 4.69 x 2.19 x 1.19 m | 62 | 91,000 |
| <img src="docs/images/hatch.jpg" alt="hatch" width="320"> | `hatch` | 4.05 x 1.96 x 1.37 m | 64 | 71,000 |
| <img src="docs/images/muscle.jpg" alt="muscle" width="320"> | `muscle` | 4.87 x 2.13 x 1.18 m | 64 | 93,000 |
| <img src="docs/images/rally.jpg" alt="rally" width="320"> | `rally` | 4.61 x 2.11 x 1.72 m | 69 | 73,000 |
| <img src="docs/images/roadster.jpg" alt="roadster" width="320"> | `roadster` | 3.92 x 1.67 x 1.02 m | 57 | 77,000 |
| <img src="docs/images/saloon.jpg" alt="saloon" width="320"> | `saloon` | 4.85 x 2.23 x 1.34 m | 68 | 89,000 |
| <img src="docs/images/supercar.jpg" alt="supercar" width="320"> | `supercar` | 4.58 x 2.30 x 1.15 m | 64 | 81,000 |
| <img src="docs/images/trail.jpg" alt="trail" width="320"> | `trail` | 3.96 x 1.97 x 1.48 m | 67 | 89,000 |
| <img src="docs/images/truck.jpg" alt="truck" width="320"> | `truck` | 5.27 x 2.48 x 1.39 m | 71 | 89,000 |

The pictures are from the game, which adds the shine, race colours, number plates and dirt.

- `models/car_<body>.glb`: ready to load, no textures, nothing else needed. Metres, glTF's axes (Y up), the car's nose towards +X.
- `src/`: what they are made from: `common.sculta` (wheels, brakes, suspension, the interior's shared shapes) and one file for each body.

## Drawing one

Each part is a node with a name. Most are where they belong. These stand at a pivot of their own, for the program to place:

| Part | Its pivot |
|---|---|
| `tyre`, `rim`, `disc`, `caliper`, `upright` (`tyre_rear`, `rim_rear` where the back's differ) | the wheel's centre, axle across the car |
| `arm_lower`, `arm_upper` | the inner end; the arm lies outwards |
| `spring`, `damper` | the top mount; one metre long, downwards |
| `wheel_steer` | its hub, facing along the car |
| `needle` | where it turns |
| `axle_front`, `axle_rear`, `leaf` (truck and 4x4) | from the wheels |

They are the left front corner's; turn them half round for the right side. Materials carry names (`paint`, `rubber`, `glass` ...), so that a
renderer can give each its own treatment. Without that they are plain colours.

## Changing one

The sources are [Sculta](https://github.com/wrong-nebula/sculta) (MIT), run by its server, `sculta-mcp`: put it on the PATH, or name it in `SCULTA_MCP`.

    src/build.sh [body ...]          # builds models/ again, four at a time
    src/check_panels.py BODY         # no two parts may share space
    src/glaze.py BODY                # draws the side windows again after a change to the roof or pillars (needs numpy)
    tests/check_models.py            # every model is whole (Python's own library alone; no Sculta)

## Where the shapes come from

No car here is a copy of a real one, and none carries a maker's name or badge. Lengths, wheelbases, tracks and tyres are those usual for each
class. The proportions of three (`gt`, `rally`, `truck`) were set beside models from
[mint.gg](https://mint.gg)'s free collection (CC0 1.0), which are not included; the surfaces are their own.

**Thanks** to mint.gg for the inspiration.

MIT licence.
