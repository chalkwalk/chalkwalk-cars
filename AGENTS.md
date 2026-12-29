# chalkwalk-cars -- notes for agents

Twelve cars as Sculta source (`src/`) and glTF (`models/`). `README.md` says how the parts are named and placed.

- Edit `src/*.sculta`, never a `.glb`. Then `src/build.sh BODY`, `src/check_panels.py BODY` (a few seconds) and `tests/check_models.py`. Commit source and
  model together.
- `common.sculta` goes in front of every body: after a change to it, build all twelve.
- Every body is cut from one hollow skin, so that its gaps are even. After a change to a roof or pillars, `src/glaze.py BODY`.
- No real maker's car, name or badge.
- Cold Intake's tests check the cars closely (gaps, glass, dials, how each fits its physics): a change here is not done until those pass too.
