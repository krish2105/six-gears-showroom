# Six gears
A motion graphics reel about the Virtus Topline. 30 seconds, upright (1080 x 1920), 30 pictures a second, 900 pictures, 120 beats a minute: one beat = 15 pictures. It works without sound.

Idea: the ball of a gear lever travels through its gate, and the film follows it. Up means the next scene comes from below, down means it comes from above, like the lever moves. Every gear shows one thing. Reverse sends the film back to its start.

| Beats | Gear | What moves | Words |
|---|---|---|---|
| 0-4 | | Six letters land, the car whips round in front of them, lamps flash | VIRTUS / in six gears. |
| 4-6 | N | The room folds into a ball, the gate draws itself, the ball rolls in and goes up to 1 | |
| 6-15 | 1 | The car turns, a new paint and a room in the same colour on every beat, then all eight at once | the names of the paints / Eight colours. |
| 15-21 | 2 | From above: one line draws the car, rulers measure it | 4,561 mm / 1,752 mm / 2,651 mm |
| 21-27 | 3 | The letters T S I pump like three pistons, numbers run up | Three cylinders. Turbo petrol. / 115 PS / 178 Nm |
| 27-35 | 4 | The car flies apart and comes back together | Body / Seats / Engine / Doors / Wheels / 486 parts in this 3D model / One car. |
| 35-43 | 5 | From above on the road, place names painted on the road | JAIPUR / LADAKH / MUMBAI / KUTCH / DELHI / 13 ROADS |
| 43-50 | 6 | The car comes out of a phone that shows the real page | It is a website. / Walk around it. / Now drive it. |
| 50-53 | R | The car reverses into the camera until it is black | R is for replay. |
| 53-60 | | The name, the address, the notice; the ball grows and becomes the first room again | Made by Krishna Mathur / six-gears-showroom.vercel.app |

Rules: plain badge, plate TOPLINE, no Volkswagen logo or slogan, "Unofficial fan project. Not linked to Volkswagen." readable. Only facts that are on the website. Words you must read stay out of the top 250 and the bottom 340 lines, where Instagram puts its own.

How it is made: `car.sh` renders the cut-out car in Blender, `clean.py` smooths its blurred edges, `src/scenes.js` draws every scene, `sound.py` makes music and clicks from sine waves and noise, `finish.sh` puts it together in `out/`.
