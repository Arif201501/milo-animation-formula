# Milo the Orange Cat and the Rain Lantern — Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Arif201501/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Arif201501/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the make.fun bounty
[u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d):
a 30-scene-locked animation formula (1–1000 characters) for "Milo the Orange Cat
and the Rain Lantern" — sound-locked, character-locked, with workflow, tools,
and a scene-by-scene map.

## Entry (976 characters)

MILO THE ORANGE CAT AND THE RAIN LANTERN — SOUND-LOCKED FORMULA.
SOUND (lock first, never vary): rain steady at -18dB + lantern hum 60Hz at -24dB
+ soft piano; same mix every scene, hum swells only when the lantern lights.
CHAR (paste verbatim in every scene): Milo, small orange tabby, white chest,
green eyes, big ears, red scarf; paper lantern half his height, warm amber glow.
WORK: 1) hero portrait + 12-angle character sheet; 2) fixed CHAR+SOUND prefix
on every prompt; 3) batch by angle (close-ups together, wides together);
4) re-generate drifted shots only; 5) grade to one LUT: amber 3200K, teal shadows.
TOOLS: Midjourney v6 --style raw --ar 16:9 stills; Runway Gen-4 motion 5;
DaVinci Resolve grade+mix; 24fps, 16:9.
SCENES: 1 Rainy street: Milo=CHAR walks in rain, wide, blue-grey. 2 Finds
lantern: Milo=CHAR, close-up, amber flicker, rain steady. 3 Lights: Milo=CHAR
lifts lantern, crane up, hum swells. 4 Glow: Milo=CHAR bathed in amber, rain
steady, hum holds.

## How it works

`main.py` writes the entry to `/output/entry.txt` and validates it:
1–1000 characters, all required blocks present (SOUND, CHAR, WORK, TOOLS,
SCENES), and every scene carries the `Milo=CHAR` character lock.
