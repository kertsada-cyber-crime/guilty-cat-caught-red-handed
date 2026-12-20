# Caught Red-Handed: The Guilty Cat

[![make.fun · u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d.svg)](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)
[![rank](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d/kertsada-cyber-crime/guilty-cat-caught-red-handed/rank.svg)](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)
[![reward](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d/kertsada-cyber-crime/guilty-cat-caught-red-handed/reward.svg)](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)

Entry for the [Caught Red-Handed: The Guilty Cat bounty](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d) on make.fun.

## The picture

A wordless-until-the-last-line, funny kitchen scene, drawn entirely in code: a dramatically guilty orange tabby sits beside a freshly knocked-over coffee mug — the mug on its side, a big brown puddle spreading across the rug, coffee droplets still frozen mid-air, paw prints trailing through the spill. The cat's eyes are huge and locked on the viewer, ears flattened back, a sweat drop by its head, and one front paw still raised mid-air, caught in the act. Its tail tip rests in a little blob of spilled coffee: the evidence. The caption underneath delivers the denial: *"It was already like that."*

![A guilty cat beside a knocked-over coffee mug](entry.png)

## Run

```sh
python3 gen_image.py   # redraws entry.png (1024x1024, deterministic)
python3 -P -s main.py  # writes /output/entry.png (the grader's entrypoint)
python3 test_entry.py  # local gate checks (11/11)
```

`gen_image.py` draws the picture with PIL (build time, local). `main.py` is standard library only, no network: it copies the shipped `entry.png` to `/output/entry.png`, so the entry works whatever the grading sandbox ships.
