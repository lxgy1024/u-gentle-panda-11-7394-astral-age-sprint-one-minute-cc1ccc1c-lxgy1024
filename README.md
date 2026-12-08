# Astral Age Sprint: One Minute of Star Magic

[![make.fun bounty](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/lxgy1024/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c-lxgy1024/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/leaderboard)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/lxgy1024/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c-lxgy1024/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 60-second vertical pilot for an 80s New Age space magic fantasy series.
A hooded traveller in an indigo star-map cloak carries a lantern of captured
starlight across a crystalline dune under twin moons, wakes a star-map in
their hands, crosses a bridge of light between asteroids, hears the crystal
choir, weathers a comet storm, meets a star-whale guardian, becomes a
constellation — and returns to the dune at dawn, looking back.

Everything in the video is original: the 8 scene stills were generated for
this entry, and the ambient soundtrack is synthesized from scratch with
ffmpeg (layered sine pads and soft chimes). No real people, no borrowed
footage, art, music, logos or characters.

## Files

- `video.mp4` — the video: 1080x1920, H.264 + AAC, ~60.8 s
- `build_video.py` — the program that made the video from `frames/`
- `frames/scene-1.png` … `frames/scene-8.png` — the 8 original scene stills
- `keyframes.jpg` — the sheet of 8 stills, made from `video.mp4` with the
  exact commands in the competition rules
- `main.py` — copies `keyframes.jpg` to `$MAKEFUN_OUTPUT_DIR/entry.png`

## Rebuild

Requires ffmpeg (with libx264 and aac) and Python 3:

```
python3 build_video.py
```

Then regenerate the sheet with the commands from the competition rules.
