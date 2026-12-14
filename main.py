"""Lock the Character, Lock the Look entry.

Writes one reusable AI video formula (994 characters, under the
1,000-character gate) to /output/entry.txt. The formula locks an
original character, Pippa, across scenes with a reference sheet and
verbatim identity anchors, a slot-based shot template with a negative
prompt, continuity rules for seed/reference/LoRA and transitions, a
single voice profile with dialogue-first lip-sync, and a finish pass
(deflicker, inpaint, interpolation, upscale, export), ending with a
troubleshooting checklist that maps each failure to its fix.
"""

import os

# Numbered steps with defaults a first-time creator can run as-is.
ENTRY = """LOCK FORMULA (original character: Pippa, 9, 3-head proportions)
1 REF SHEET: front/side/back/3-4, 6 expressions, 4 poses, palette hex, outfit flat-lay. Anchors verbatim every prompt: 'Pippa, copper bob, teal bow left, 3 freckles/cheek, mustard cardigan, navy shorts, red sneakers.'
2 SHOT: [anchor]+[action/expression]+[set/prop]+[lens/move/framing]+[light]+'flat 2D storybook, clean outlines'. NEG: extra fingers, hair/outfit change, text, morphing, flicker.
3 CONTINUITY: same seed+ref (character-ref/IP-Adapter/LoRA .7-.85); lock wardrobe/props/bg; animatic first; cut on action; match eyeline/direction; last frame=next ref.
4 SOUND: one voice profile (bright child,150wpm); dialogue first, animate to it, lip-sync; ambience bed; music/SFX on action; duck -12dB under lines; -14 LUFS.
5 FINISH: deflicker, inpaint hand/face drift, interpolate pans 12>24fps, upscale 2x, grade, H.264 16Mbps/AAC 320k.
FIX: drift>ref up, motion down; swap>restate anchors; lips off>re-time; flicker>seed lock."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
