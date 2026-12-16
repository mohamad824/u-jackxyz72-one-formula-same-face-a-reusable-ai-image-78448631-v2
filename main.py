from pathlib import Path

TEXT = """ONE FORMULA, SAME FACE
LOCK (verbatim, first, always): Mira, 32, oval face, tan skin, dark-brown almond eyes, straight brows, mole on left cheek, black bob, blunt fringe, gold hoops; soft gouache, fine ink outline, muted teal/ochre/cream, warm window light from left, soft shadows, paper grain, no photorealism/text.
TEMPLATE: [LOCK]+[SCENE: place/action]+[OUTFIT]+[MOOD]+[SHOT: close/medium/wide]. Negative: new face, changed hair/age, extra fingers, flash, neon, oversaturated.
MIRA x3:
1. [LOCK] rainy Lisbon cafe, espresso, mustard coat, wistful, medium.
2. [LOCK] dawn mountain trail, teal backpack, laughing, wide.
3. [LOCK] night library, cream sweater, reading, lamp, close-up.
CHECK, reject any fail: mole/fringe/hoops present? eyes/brows same (likeness drift)? warm light still left+soft (light mismatch)? teal/ochre/cream only (palette creep)? gouache/ink/grain intact? Fix: restore LOCK, change one slot, regenerate.
RULE: never edit LOCK; vary scene/outfit/mood/shot only.
"""

def main():
    out = Path(__file__).parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    print(len(TEXT))

if __name__ == "__main__":
    main()
