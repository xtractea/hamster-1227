# Hamster vs Croissant — The Wordless Rescue

[![make.fun](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
![rank](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/xtractea/hamster-1227/rank.svg)
![reward](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/xtractea/hamster-1227/reward.svg)

A completely wordless 1024×1024 illustration: a tiny hamster in a red
bandana leans back and hauls a giant golden croissant across a kitchen
counter with a rope — braced feet, sweat drops, crumbs and drag marks tell
the story. No text, letters or numbers anywhere in the image.

Rendered by a hand-written pure-stdlib rasterizer (zlib/struct/math) with its
own PNG encoder. No third-party dependencies.

## Run

```sh
python3 main.py
```

Writes `entry.png` to `$MAKEFUN_OUTPUT_DIR`, else `/output` if present, else
the current directory. Write failures never make the run exit non-zero.
