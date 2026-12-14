"""Lock the Character: writes the Miro character-lock formula to entry.txt."""
import os

ENTRY = """LOCK MIRO
1 SHEET front/side/back+6 faces+4 poses=ref.png.Anchors verbatim EVERY prompt:Miro,9,round face,amber eyes,copper bob,teal streak his-left,5-freckle arc right cheek,4-heads,mustard coat#E8A317,red scarf,navy shorts,teal boots.LoRA if supported(15 imgs,miro9),else ref.75.
2 SHOT '[anchors],[action],[emotion],[wide/med/close 35mm eye-level],[dawn light],flat2D,[bg plate] seed4217 16:9' Neg:extra fingers,hair/outfit change,3D,text.
3 LOCK seed+1/shot;freeze ref/LoRA,wardrobe,props,bg(change on-screen only);cut on action,match eyeline;dissolve=time jump.4 takes,keep thumbnail match.
4 VOICE one clone,all lines one session:bright child,lisp,150wpm;≤12 words/shot,.3s pause;lip-sync final audio,check close-up mouths;ambience-24dB,music-18dB ducked,SFX on action.
5 FINISH edit>upscale2x>24fps>deflicker;inpaint hands/eyes from sheet;1080p CRF16,-14LUFS.
6 FIX drift>ref.85;morph>anchors first;flicker>less motion+keyframes;lip-slip>shorten+resync.Ship if stranger names Miro muted 1s."""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
