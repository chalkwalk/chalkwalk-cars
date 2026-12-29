#!/usr/bin/env python3
"""Reads every models/car_*.glb and checks what a program that draws them relies on: the parts all cars have, whole numbers of triangles,
finite corners, normals of length 1, a size a car has, and no picture or extra file needed. Standard library only.

Usage: tests/check_models.py [--table]      (--table: prints README's table of the cars)
"""
import array
import glob
import json
import math
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# what every car has; the rest (doors, boot, wings, scoops ...) depends on the body
EVERY = {"body", "tyre", "rim", "disc", "caliper", "upright", "wheel_steer"}
ROAD = {"glass", "gauges", "needle", "plate_rear", "lights_front", "lights_rear"}  # every one but the single-seater
SOURCES = {os.path.basename(p)[:-7] for p in glob.glob(os.path.join(HERE, "../src/*.sculta"))} - {"common"}


def read(path):
    b = open(path, "rb").read()
    magic, version, size = struct.unpack("<4sII", b[:12])
    assert magic == b"glTF" and version == 2 and size == len(b), "not a whole .glb"
    n = struct.unpack("<I", b[12:16])[0]
    j = json.loads(b[20:20 + n])
    return j, b[28 + n:]


def corners(j, data, index, width):
    a = j["accessors"][index]
    v = j["bufferViews"][a["bufferView"]]
    assert a["componentType"] == 5126 and v.get("byteStride", 4 * width) == 4 * width, "corners not packed floats"
    at = v.get("byteOffset", 0) + a.get("byteOffset", 0)
    out = array.array("f", data[at:at + 4 * width * a["count"]])
    assert len(out) == width * a["count"], "corners cut short"
    return out


def check(path, needs):
    j, data = read(path)
    assert not j.get("images") and all("uri" not in b for b in j["buffers"]), "needs another file"
    names, triangles, lo, hi = set(), 0, [1e9] * 3, [-1e9] * 3
    posed = {"tyre", "tyre_rear", "rim", "rim_rear", "disc", "caliper", "upright", "arm_lower", "arm_upper", "spring", "damper", "wheel_steer",
             "axle_front", "axle_rear", "leaf", "needle"}
    for node in j["nodes"]:
        if "mesh" not in node:
            continue
        assert node["name"] not in names, node["name"] + " twice"
        names.add(node["name"])
        for p in j["meshes"][node["mesh"]]["primitives"]:
            xyz = corners(j, data, p["attributes"]["POSITION"], 3)
            nor = corners(j, data, p["attributes"]["NORMAL"], 3)
            assert all(map(math.isfinite, xyz)), node["name"] + ": a corner is not a number"
            count = j["accessors"][p["indices"]]["count"] if "indices" in p else len(xyz) // 3
            assert count and count % 3 == 0, node["name"] + ": not whole triangles"
            bad = sum(1 for i in range(0, len(nor), 3) if abs(math.hypot(*nor[i:i + 3]) - 1) > 0.02)
            assert bad * 1000 <= len(nor), f"{node['name']}: {bad} normals not of length 1"
            triangles += count // 3
            if node["name"] not in posed:
                for k in range(3):
                    lo[k], hi[k] = min(lo[k], min(xyz[k::3])), max(hi[k], max(xyz[k::3]))
    assert needs <= names, "without " + ", ".join(sorted(needs - names))
    size = [hi[k] - lo[k] for k in range(3)]  # (glTF: x along, y up, z across, mirrors and all)
    assert 3 < size[0] < 6 and 0.8 < size[1] < 2.2 and 1.4 < size[2] < 2.6, f"size {size}"
    return names, triangles, size


if __name__ == "__main__":
    wrong, seen = 0, set()
    for path in sorted(glob.glob(os.path.join(HERE, "../models/car_*.glb"))):
        body = os.path.basename(path)[4:-4]
        seen.add(body)
        try:
            names, triangles, size = check(path, EVERY if body == "formula" else EVERY | ROAD)
            if "--table" in sys.argv:
                print(f"| `{body}` | {size[0]:.2f} x {size[2]:.2f} x {size[1]:.2f} m | {len(names)} | {triangles // 1000},000 |")
            else:
                print(f"{body}: {len(names)} parts, {triangles} triangles")
        except (AssertionError, KeyError, ValueError, struct.error) as e:
            wrong += 1
            print(f"{body}: WRONG: {e!r}")
    if seen != SOURCES:
        wrong += 1
        print("models and sources differ:", sorted(seen ^ SOURCES))
    sys.exit(wrong > 0 or not seen)
