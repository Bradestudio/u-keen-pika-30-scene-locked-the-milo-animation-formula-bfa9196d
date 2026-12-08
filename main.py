"""Scene-Locked: The Milo Animation Formula.

Writes the formula text to /output/entry.txt (OUTPUT_DIR env var may
override the output directory for local testing; default is /output).

Stdlib only, no network, no file reads, deterministic.
"""

# Why the formula is scene-locked: the LOCK string is pasted verbatim into
# every prompt so the model cannot re-describe Milo differently per scene,
# and seed 42 plus the fixed TEMPLATE (palette, lens, fps, audio motif)
# removes the other drift axes — lighting, framing, and sound stay pinned
# while only the action line changes. That is why the workflow can reject
# shots purely on eyes/chest/tail mismatch: everything else is already
# deterministic by construction, so a mismatch can only come from the model
# ignoring the LOCK, which means regenerate, not reword.

import os

ENTRY = (
    'MILO FORMULA \u2014 "Milo the Orange Cat and the Rain Lantern"\n'
    'LOCK (paste verbatim every scene): "Milo, orange tabby, round face, '
    'big amber eyes, white chest patch, short tail, dark tip, wet fur in '
    'spikes." Never reword; drift=regenerate.\n'
    'TEMPLATE: [LOCK]+[action]+"cinematic 3D, volumetric light, teal rain '
    'palette, amber lantern glow, 24fps, 16:9, shallow focus, slow '
    'dolly-in."\n'
    'SOUND: piano+strings 72bpm D major, same motif; rain -18dB + lantern '
    'hum 60Hz -30dB every scene; narrator, same voice ID.\n'
    'WORKFLOW: 1) Reference still, seed 42. 2) 6 scenes x 5s, same '
    'seed+LOCK. 3) Reject shots where eyes/chest/tail differ. 4) Grade LUT '
    '"Rain Amber", mix -14 LUFS. TOOLS: Runway Gen-4 (motion 5), Midjourney '
    'v7 (seed 42, 16:9), DaVinci (LUT, -14 LUFS), ElevenLabs '
    '(Milo-Narrator).\n'
    'SCENES: 1 Rainy street, Milo under awning, lantern dark. 2 Lantern '
    'flickers on. 3 Milo follows glow down alley. 4 Lantern lights puddles. '
    '5 Milo curls by lantern, rain eases. 6 Dawn: lantern dims, Milo sleeps '
    'in warm light.'
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
