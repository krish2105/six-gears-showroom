# This is not an ad
A 30 second reel, upright (1080 x 1920), 30 pictures a second, 900 pictures, 120 beats a minute: one beat = 15 pictures, every cut on a beat. It has to work without sound.

Idea: it looks like a car commercial for one and a half seconds. Then it says what it is: a job application to Volkswagen India. The film shots prove the film, the dive into the phone proves the website, the wireframe proves the 3D.

| Pictures | What we see | Words |
|---|---|---|
| 0-44 | Film: the car comes at us at sunrise (M2) | This is not an ad. |
| 45-89 | Film: low chase into the sun (M4) | It is my job application. |
| 90-119 | Film: it comes at us and goes past (P1) | |
| 120-194 | New: the car stands at the roadside, a phone turns into the picture with the same car on it, and we dive into the screen | Dear Volkswagen India, |
| 195-254 | Website: the same car, turned with a finger, a new paint on each beat | I built the Virtus its own showroom. |
| 255-299 | New: the phone in the dark studio, the real size car behind it; the gears change by scrolling | Scroll to change gear. |
| 300-329 | Website: the doors open | Open the doors. |
| 330-359 | Website: a look around the cabin | Sit inside. |
| 360-419 | Website: driving on a phone, with its controls | A test drive before the test drive. |
| 420-479 | Website: four roads, one on each beat | 13 roads, in the browser: Jaipur / Ladakh / Rann of Kutch / Mumbai |
| 480-569 | New: the car as wires, then clay, then paint | No shoot. No real car. / Every part is built in 3D. |
| 570-629 | One beat each | 3D. / Film. / Sound. / Website. |
| 630-659 | Film: full speed from the side (M5) | |
| 660-764 | Film: it stands at the edge of the road (H) | Volkswagen India, let's build the next one. |
| 765-899 | Dark: the front, lamps on, then off, black, so it loops | KRISHNA MATHUR, 3D, film and web, the address, how to reach me, the notice |

Rules: plain badge, plate TOPLINE, no Volkswagen logo or slogan. "Unofficial fan project. Not linked to Volkswagen." stays readable. Nothing on the screen may claim more than is true.

How it is made: `ad/hire.py` draws the phone and the car as wires, clay and paint; `ad/hand.py` holds the phone's movement, so `ad/hire_cut.py` can lay the page on its screen at full sharpness; `reel/clip.mjs` films the live page (`node clip.mjs w_turn,w_doors,w_drive,w_gears`); `ad/hire_sound.py` makes the sound. All together:

    FILE=ad/hire.py OUT=hire zsh ad/all.sh 1 GEARS DIVE PAINT CLAY WIRE WHERE
    T=out/hire NAME=hire COVER=22 GAIN=.62 zsh ad/finish.sh python3
