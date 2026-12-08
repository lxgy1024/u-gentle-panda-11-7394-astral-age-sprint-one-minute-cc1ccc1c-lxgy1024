#!/usr/bin/env python3
"""Build video.mp4 for 'Astral Age Sprint: One Minute of Star Magic'.

Assembles the 8 original scene stills in frames/scene-*.png into a 60.75 s
vertical (1080x1920) video: each scene plays 8.25 s with a slow Ken Burns
zoom/pan, joined by 0.75 s crossfades, over an original synthesized ambient
soundtrack (layered sine pads and soft chimes made with ffmpeg's aevalsrc;
no borrowed music, footage, art or sound).

Requires: ffmpeg with libx264 and aac (ffmpeg 8.x used here).
Run:  python3 build_video.py
Out:  video.mp4 (H.264 + AAC, 1080x1920, ~60.75 s)
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FRAMES = [os.path.join(HERE, "frames", f"scene-{i}.png") for i in range(1, 9)]
OUT = os.path.join(HERE, "video.mp4")

CLIP = 8.25        # seconds per scene clip
XFADE = 0.75       # crossfade duration
FPS = 30
W, H = 1080, 1920
FRAMES_PER_CLIP = int(CLIP * FPS)  # 247 (zoompan d counts frames)


def build_filter() -> str:
    """One zoompan clip per scene, then a chain of xfades."""
    parts = []
    for i in range(8):
        # Even scenes zoom slowly in, odd scenes zoom slowly out, so the
        # motion alternates instead of repeating the same move 8 times.
        if i % 2 == 0:
            zoom = "min(zoom+0.00045,1.12)"
        else:
            zoom = "max(1.12-0.00045*on,1.0)"
        parts.append(
            f"[{i}:v]scale=2160:3840,zoompan=z='{zoom}':d={FRAMES_PER_CLIP}"
            f":x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps={FPS},"
            f"settb=AVTB[v{i}]"
        )
    # Chain the xfades: after k xfades the stream is (k+1)*CLIP - k*XFADE long,
    # and the next transition starts XFADE before its end.
    prev = "v0"
    total = CLIP
    for i in range(1, 8):
        offset = total - XFADE
        parts.append(
            f"[{prev}][v{i}]xfade=transition=fade:duration={XFADE}"
            f":offset={offset:.2f}[x{i}]"
        )
        prev = f"x{i}"
        total = total + CLIP - XFADE
    parts.append(f"[{prev}]format=yuv420p[vout]")
    return ";".join(parts)


def build_audio() -> str:
    """Original ambient pad: detuned low sines with a slow swell, plus a soft
    chime at the start of each scene (every 7.5 s) and a fainter one halfway
    through it. Everything is synthesized here; nothing is sampled."""
    total = 8 * CLIP - 7 * XFADE  # 60.75 s
    pad = (
        "0.10*sin(2*PI*55*t)"
        "+0.08*sin(2*PI*82.41*t)"
        "+0.06*sin(2*PI*110*t)*(0.5+0.5*sin(2*PI*0.05*t))"
        "+0.05*sin(2*PI*164.81*t)"
        "+0.04*sin(2*PI*220*t)*(0.5+0.5*sin(2*PI*0.07*t+1))"
        "+0.015*sin(2*PI*880*t)*(0.5+0.5*sin(2*PI*0.11*t))"
    )
    chime = (
        "0.06*exp(-2.5*mod(t,7.5))*sin(2*PI*523.25*t)"
        "+0.04*exp(-2.5*mod(t+3.75,7.5))*sin(2*PI*783.99*t)"
    )
    return (
        f"aevalsrc='{pad}+{chime}':s=48000:d={total:.2f},"
        f"afade=t=in:st=0:d=3,afade=t=out:st={total - 3:.2f}:d=3,"
        f"loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[aout]"
    )


def main() -> int:
    for f in FRAMES:
        if not os.path.exists(f):
            print(f"missing frame: {f}", file=sys.stderr)
            return 1
    filt = build_filter() + ";" + build_audio()
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for f in FRAMES:
        cmd += ["-loop", "1", "-t", str(CLIP), "-i", f]
    cmd += [
        "-filter_complex", filt,
        "-map", "[vout]", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "23",  # CRF 23 keeps video.mp4 under GitHub's 25 MB web-upload limit
        "-c:a", "aac", "-b:a", "128k",
        "-movflags", "+faststart",
        "-t", f"{8 * CLIP - 7 * XFADE:.2f}",
        OUT,
    ]
    print("building video.mp4 ...")
    subprocess.run(cmd, check=True)
    print(OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
