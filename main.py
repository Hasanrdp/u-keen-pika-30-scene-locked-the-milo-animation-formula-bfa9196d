#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt and verifies it against the pinned
hash and byte count before writing, so a changed output fails loudly here
instead of silently reaching the judge.
"""
import hashlib
import os

TEXT = """MILO ANIMATION FORMULA - run as written.
LOCK (paste verbatim into every scene prompt): Milo, a small orange tabby cat, white chest, green eyes, red scarf, same size in every shot. LOOK: warm amber lantern light against cool teal rain, soft fog, cinematic. SOUND: steady rain loop, low lantern hum, same music bed, no dialogue.
FORMULA: [LOCK] + Scene + Camera + Light + Sound; seed 7, 24 fps, 16:9, same negative prompt.
S1 Rainy street: Milo shelters under an awning; wide shot.
S2 Lantern shop: Milo finds the glowing lantern; close-up.
S3 Alley: lantern lights the wet path; tracking shot.
S4 Rooftop: rain eases, lantern rises; crane up.
S5 Finale: lantern glow warms the street, Milo smiles; slow push-in.
WORKFLOW: 1 lock bible and seed 2 storyboard 5 scenes 3 generate each scene from FORMULA 4 compare cat, look and sound with LOCK 5 re-render any drift 6 cut, mix rain and hum at -18 dB. TOOLS: image model for keyframes, video model for motion, same seed throughout."""

EXPECTED_SHA256 = "cf217c2bab977b6995c0f3da567ece061f6258f9966fc8404e60018782423952"
EXPECTED_BYTES = 977


def main():
    data = TEXT.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    assert len(data) == EXPECTED_BYTES, f"byte count {len(data)} != {EXPECTED_BYTES}"
    assert digest == EXPECTED_SHA256, f"sha256 {digest} != {EXPECTED_SHA256}"
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "wb") as f:
        f.write(data)
    print(f"wrote entry.txt: {len(data)} bytes, sha256 {digest}")


if __name__ == "__main__":
    main()
