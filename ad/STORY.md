# Some alarms are worth it
A 30 second film, upright (1080 x 1920), 30 pictures a second, 900 pictures. 120 beats a minute: one beat = 15 pictures, and every cut sits on a beat.

Idea: everybody in India who loves driving knows it. The road is only yours before the city wakes up. So the alarm rings at 5:42, and it is worth it.

| Shot | Pictures | What we see | Words |
|---|---|---|---|
| S1 | 0-74 | Black. An alarm buzzes. Light travels over the bonnet | 5:42 AM |
| S2 | 75-119 | Head lamp, very near: it flickers and wakes up | |
| S3 | 120-164 | A light runs along the side of the car | The city is asleep. |
| S4 | 165-194 | Tail lamp, very near: red comes on | |
| S5 | 195-239 | Inside: the dials say 5:42, Good morning. The engine starts | |
| S6 | 240-299 | Front, low: both lamps on, the car stands in the dark | The road is not. |
| D1 | 300-359 | A mountain bend before the sun: the car comes to us | |
| D2 | 360-404 | It goes round the bend and away, tail lamps red | |
| M1 | 405-449 | First sun. Low beside the front wheel at full speed | |
| M2 | 450-509 | Front three-quarter, the camera car just ahead | |
| M3 | 510-554 | Inside, at the wheel, the road ahead | |
| M4 | 555-614 | Low chase, into the sun | |
| M5 | 615-644 | From the side, everything streaks | |
| P1 | 645-689 | It comes at us and goes past | |
| H | 690-794 | It stands at the edge of the road, the sun just up | Some alarms are worth it. |
| E | 795-899 | Dark again: the front, name, address, notice. Lamps off, black, so it loops | TOPLINE |

Rules: plain badge, plate TOPLINE, no Volkswagen logo or slogan. "Unofficial fan film. Not linked to Volkswagen." stays readable.

Make it: `node ad/screens.mjs` (needs the page server), `python ad/ground.py`, `python ad/ground.py pink_sunrise_8k`, `blender -b -P ad/half.py`, `OUT=full ad/all.sh 1 S1 S2 …`, `python ad/sound.py music.wav`, `python ad/cut.py film.mp4 music.wav`.
