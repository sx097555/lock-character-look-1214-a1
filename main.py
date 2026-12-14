import os

ENTRY = """LOCK THE LOOK—Milo, round-faced fox kit: amber eyes, cream muzzle, notched left ear, teal scarf, mustard coat, 3-head proportions; never change.
1 REF front/side/back/¾, 6 expressions, 4 poses, palette hexes, prop/bg plates; approve first. LoRA/adapter (20–30 imgs) or char-ref .75; lock model+seed.
2 SHOT [anchors verbatim]+[action]+[place/time]+[35mm eye-level push]+[soft key/teal shadow]+[flat 2D clean line]; NEG extra limbs, hair/outfit change, text, morph.
3 CONTINUITY start=last good frame; fixed wardrobe/props/bg; match eyeline/direction; cut on action, 6–12f dissolve; 4 takes, on-model only.
4 SOUND one voice clone (young warm 150wpm); record dialogue first, .3s pauses, lip-sync phonemes; ambience −28dB, music −18dB duck −6dB, SFX on contact.
5 FINISH denoise/deflicker, inpaint hands/eyes, interpolate 12→24fps, upscale 2× last; export 1080×1920 H.264 24fps sRGB −14 LUFS.
FIX drift ↑ref ↓motion; flicker lock seed; sync re-time audio; mush shorten/regenerate."""

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
