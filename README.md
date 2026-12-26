# Six gears showroom

A car showroom you can scroll: six colours, a light tunnel, an evening road and a showroom, then the same car in live 3D, with a cabin to sit in, an engine under the bonnet, and thirteen roads to drive. The car was modelled in Blender by scripts. The page is plain JavaScript with three.js.

**Open it: https://six-gears-showroom.vercel.app**

> Unofficial fan project. Not linked to Volkswagen. The car is a Virtus Topline, with both the face sold from 2022 and the one shown in December 2026, modelled from public photos, with a plain badge instead of the logo. Volkswagen, Virtus, Topline and TSI are names that belong to Volkswagen and are used here only to say which car this is.

![Twelve moments from the reel](docs/reel.jpg)

![The cabin, the engine bay and the first four roads, as they look in the browser](docs/live.jpg)

![Nine roads: JLN Marg, Pink City bazaar, Amer Road, Nahargarh, Statue Circle, Marine Drive, Kartavya Path, Ladakh and the Rann of Kutch](docs/roads.jpg)

The 42-second reel, with sound, is in the [first release](../../releases/tag/v1.0).

## The film: "Some alarms are worth it"

![Sixteen moments from the film](docs/film.jpg)

A 30-second fan film about an early morning drive, made by Krishna Mathur. Upright, 1080 x 1920, 900 pictures at 30 a second, every one rendered in Blender Cycles: a dark studio, a mountain bend before the sun, then an open road at sunrise. The sound and the music are made by a script too. The story, shot by shot, is in [ad/STORY.md](ad/STORY.md). **[Download the film, with sound](../../releases/tag/v1.1)**. Unofficial fan film, not linked to Volkswagen.

## The reel: "This is not an ad"

![Sixteen moments from the reel](docs/hire.jpg)

"It is my job application." Thirty seconds that show the film and this website together, made by Krishna Mathur: a phone turns into the picture, we dive into its screen, look around the showroom and drive through India, then the car turns from wires to clay to paint. The story, shot by shot, is in [ad/hire/STORY.md](ad/hire/STORY.md). **[Download the reel, with sound](../../releases/tag/v1.2)**. Unofficial fan project, not linked to Volkswagen.

## The motion graphics reel: "Six gears"

![Sixteen moments from the motion graphics reel](docs/six-gears.jpg)

Thirty seconds of moving letters, flat colours and the 3D car, made by Krishna Mathur. The ball of a gear lever travels through its gate, and every gear shows one thing: colour, size, engine, parts, roads and this website. Reverse sends the film back to its start. The story, beat by beat, is in [motion/STORY.md](motion/STORY.md). **[Download the reel, with sound](../../releases/tag/v1.3)**. Unofficial fan project, not linked to Volkswagen.

## Run the page

You need [Node.js](https://nodejs.org) 22 or newer.

```bash
npm start
```

Then open http://localhost:5320. Everything the page needs is in `reel/page/`, so nothing has to be installed or built first.

## What you can do on the page

- Scroll to change gear: each of the six gears is a colour, and scrolling on takes the last car for a drive. You can also click the gears or press 1 to 6. "Go to the 3D car" skips the film.
- Pick a car in the showroom and read its details.
- Turn the car in 3D, change its paint, switch on the lamps, and take a photo.
- Switch between the 2022 face and the one shown in December 2026.
- Tap a door to open it. Sit in the driver's seat or the back seat, and look under the bonnet and in the boot.
- Stand the car in six places: a race track, a sea road, a morning street, a roof at night, a garage and a studio.
- Drive thirteen roads yourself. Jaipur: JLN Marg, the Pink City bazaar, Amer Road past Jal Mahal, the Nahargarh hill road, and Statue Circle at night. India: Marine Drive, Kartavya Path, a Ladakh mountain road, and the Rann of Kutch. Also a city in the rain, monsoon hills, a coast at sunset, and Dubai. The bends of the nine Indian roads come from OpenStreetMap.
- Change lanes with a tap, a swipe or `A` and `D`: the indicator goes on, the car waits for a gap, and on a two-way road it moves back when somebody comes. Or switch to the wheel and pedals and steer yourself. `W` and `S` are the pedals, space is the handbrake, `H` is the horn. You can change the model year and the colour while driving. There are ten cameras, indicators, high beam, other traffic, and a recorded horn.
- Compare the Topline with the other versions.
- On a phone, place the car in your driveway at real size, in any paint (Quick Look on iPhone, Scene Viewer on Android). Where neither opens, such as inside Instagram, the page shows the car over your own camera.

## How the film scrolls smoothly

The film has 1,260 pictures. Loading them as separate files was too slow, so `reel/film.py` packs them as H.264 in small parts and `reel/page/film.js` unpacks them with the browser's `VideoDecoder`. A small version of the whole film loads first and a sharp one takes over. If the video chip gives up or goes quiet, `film.js` starts it again, and after five tries the page shows separate pictures from `reel/page/fs`, so scrolling never stops working. Every eighth picture stands on its own, so the page can jump anywhere. Browsers without `VideoDecoder` get separate pictures, every fourth one, from `reel/page/fs/`.

In Chrome at phone size on a slowed connection, the live page went from about 4 new pictures a second to about 58.

## How the live 3D stays smooth

- Phones get a lighter car (about 360,000 triangles instead of 1.2 million) and lighter roads.
- The light on the walls, the ground and the cabin is worked out once in Blender and stored in the files, so the browser does not have to.
- The cabin, the engine bay, the new face and each road load only when they are needed.
- If pictures start to come late, the page lowers its sharpness a little, and raises it again when there is time to spare.
- The next road is put together out of sight, a few milliseconds of work before each picture, while the old one keeps moving. Then they change places in one moment, so there is no loading screen between roads. While you drive, the other roads are fetched quietly.
- The 3D car never leaves an empty stage. A ready-made picture of the first view (60 KB, made by `site3d/still.mjs` with the site's own engine) stands there at once, the light car (3 MB) takes over, and on computers the fine car changes places with it between two pictures. `site3d/swap.mjs` checks that nothing but the detail changes, and `site3d/arrive.mjs` shows second by second what a visitor sees.
- A page that stayed open while a new version was published notices it and loads the new one, but never while you are driving.

On a MacBook Pro with an M4 Pro, all thirteen roads, seen from behind, from the side and from the driver's seat, measured 62 to 63 pictures a second, in a 1440 x 860 window drawn at 2489 x 1486 and with the phone version at phone size. `node site3d/pace.mjs 1440 860 jln ladakh coast` measures it again for the roads you name.

## How close is the car?

![Real car above, Blender model below](compare/front.jpg)

Photo: [Dairokkan9, Wikimedia Commons](https://commons.wikimedia.org/wiki/File:2023_Volkswagen_Virtus_Topline_front_20230520.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), cropped and resized. This comparison is shared under the same licence. The back is in `compare/rear.jpg`.

## What is where

| Folder | What it holds |
|---|---|
| `match/` | Finds where the photos were taken from and turns traced edges into 3D curves |
| `model/` | Builds the car, one script for each part |
| `reel/` | The four film sets, the laptop shot, the music and the scripts that join them |
| `reel/page/` | The website, ready to serve |
| `site3d/` | Takes the car out of Blender for the live 3D view and the phone view |
| `site3d/world/` | Builds the thirteen roads and works out their light |
| `site3d/drive/` | Drives the car along them: road, rain, mirrors, traffic and sound |
| `ad/` | The film "Some alarms are worth it" and the reel "This is not an ad": story, shots, sound, titles and cut |
| `motion/` | The motion graphics reel "Six gears": story, car pictures, scenes, sound and cut |
| `compare/` | Real photo beside our model |

## Make it again

This part was written on a Mac with an M4 Pro, for Blender 5.3. It also needs ffmpeg, Google Chrome, and Python with numpy and Pillow. Set `BLENDER` to the path of Blender, for example `/Applications/Blender.app/Contents/MacOS/Blender`. Every command starts in the main folder.

1. Install the tools, then build the car and render one picture of it:

```bash
npm install
```

```bash
./go.sh "body lamp nose wheel inner side back tail detail cabin face" car.png 64
```

2. Work out clean reflections for the paint:

```bash
reel/run.sh fair && python3 reel/fairfit.py
```

3. Render the four film sets (this takes hours; steps 3 and 7 make about 5 GB of pictures), then pack them for the page:

```bash
reel/all.sh && python3 reel/film.py && python3 reel/shrink.py
```

4. Take the car out for the live 3D view. `DRAFT=1.6` makes lighter wheels, so the file stays near 7 MB instead of 9:

```bash
DRAFT=1.6 ./go.sh wheel
```

```bash
cd site3d && ../reel/run.sh ../site3d/export && python3 repair.py && node ao.mjs 512 && node pack.mjs && node ar.mjs && node ar.mjs new && ../reel/run.sh ../site3d/ar_usd
```

5. Build the cabin and engine bay for the live view, then the roads (`city`, `hills`, `coast`, `dubai`, `jln`, `pinkcity`, `amer`, `nahargarh`, `statue`, `marine`, `kartavya`, `ladakh`, `rann`). `sheet_jaipur.py` and `sheet_india.py` paint the pictures the nine Indian roads share, `ring.py` renders the far mountains and skylines, and `site3d/routes.py` works out the bends from map data you download from OpenStreetMap. After a road is built, `site3d/cuts.py` finds the joints between its houses, so that in a bend every house stays straight and only the joints turn. The roads need the Poly Haven files named in [CREDITS.md](CREDITS.md) in `renders/polyhaven/`. `site3d/world/trees.py` makes the pictures of the trees first, `site3d/world/heavy.py` with `site3d/pack-traffic.mjs` makes the other traffic, `site3d/places.py` prepares the photographed places, and `site3d/horn.py` cuts the horn. Each file says at the top how to run it:

```bash
$BLENDER -b --factory-startup -P site3d/detail.py && (cd site3d && node pack-detail.mjs)
```

```bash
python3 site3d/world/sheet_city.py && $BLENDER -b --factory-startup -P site3d/world/bake.py -- city && (cd site3d && node pack-world.mjs city) && python3 site3d/world/pictures.py city
```

```bash
npm run studio
```

6. Record the page and make the sound:

```bash
cd reel && node shoot.mjs 0 1260 && node caption.mjs && python3 sound.py sound.wav
```

7. Film the laptop and join the reel:

```bash
cd reel && ./all.sh desk && ./edit.sh
```

8. Make the 30-second reel and the 15-second story for Instagram. `clip.mjs` films the live page picture by picture (serve it first with `node reel/page/serve.mjs`), `lap.sh` films it on the laptop, `sound.mjs` plays the page's own engine and horn, and `cut.mjs` adds the cuts and captions:

```bash
cd reel && node clip.mjs all && ./lap.sh && node sound.mjs reel && node cut.mjs reel && ./join.sh reel
```

9. Make the film. It needs the car from step 1, the page running (`npm start`) for the car's displays, and the Poly Haven files named in [CREDITS.md](CREDITS.md), with the two places as 8K HDR files in `renders/polyhaven/places/`. Each shot runs in a Blender of its own, pictures that exist are kept, and all sixteen shots take a few hours. `ad/check.py` looks for missing, flat and doubled pictures, and `finish.sh` adds sound and titles and writes the videos and the cover to `ad/out/`:

```bash
node ad/screens.mjs && python3 ad/ground.py && python3 ad/ground.py pink_sunrise_8k && $BLENDER -b --factory-startup -P ad/half.py
```

```bash
OUT=full PCT=100 SPP=48 ad/all.sh 1 S1 S2 S3 S4 S5 S6 D1 D2 M1 M2 M3 M4 M5 P1 H E && python3 ad/check.py full 1 && ad/finish.sh python3
```

10. Make the reel "This is not an ad". It uses pictures from the film (step 9) and from the live page (step 8), so make those first. With the page running (`npm start`):

```bash
(cd reel && node clip.mjs w_turn,w_doors,w_drive,w_gears) && FILE=ad/hire.py OUT=hire PCT=100 SPP=48 ad/all.sh 1 GEARS DIVE PAINT CLAY WIRE WHERE && T=out/hire NAME=hire COVER=22 GAIN=.62 ad/finish.sh python3
```

11. Make the motion graphics reel "Six gears". It needs the car from step 1. With the page running (`npm start`), the first command films it for the phone in gear 6. The second renders 340 cut-out pictures of the car (about an hour), the third smooths them, draws all 900 pictures of the reel, makes the sound and writes the videos to `motion/out/`. `motion/qa.py` looks for stuck pictures and measures the sound:

```bash
(cd reel && node clip.mjs m_turn,m_drive) && mkdir -p motion/frames && cp -R reel/frames/reel/m_turn reel/frames/reel/m_drive motion/frames/
```

```bash
SPP=14 motion/car.sh && motion/finish.sh python3 && python3 motion/qa.py motion/out/six-gears.mp4
```

To press every button and check many window sizes, start the page with `npm start`, then:

```bash
cd site3d && node page.mjs /tmp/page 1440 860 && node page.mjs /tmp/phone 390 760 && node sizes.mjs /tmp/size
```

`site3d/play.mjs W H ROAD` drives like a person: changes lanes (tap, swipe, key), waits for a gap, stops, switches to wheel and pedals, and changes the car and its colour. `site3d/lost.mjs` checks what a visitor sees when the car file is lost on the way (once, every time, or with 3D switched off). `site3d/ar-check.mjs` asks for every driveway car in every colour and looks inside each file, and `site3d/pace.mjs` times the driving pictures. `site3d/taps.mjs 390 664` puts a finger on every control at phone size: is it there, is it big enough, does anything lie over it, and does something happen? Add `early` to tap before the car has loaded, or `webkit` for Safari's engine (needs `WEBKIT=` with the path to Playwright's WebKit).

`site3d/maker.mjs` checks the maker's name and the contact buttons at six window sizes. The call button is only on the live website: `reel/publish.py` adds it when there is a phone number in `reel/contact.txt`, which is not part of this project.

Render one set at a time. Two Blender renders at once can use up the graphics memory.

## Good to know

- The film, the 42-second reel and "Six gears" show the 2022 face, except for the page on the phone in gear 6. The live 3D has both.
- It has not been tested on real phones yet, only at phone sizes in Chrome and in Safari's engine on a Mac.
- Driving is a relaxed game, not a simulator. In easy lanes the car follows the road and you choose the lane and the speed.
- The Indian roads are not maps. The bends are real, but buildings and sights stand closer together than in real life, and each road repeats after about 900 metres.
- The driveway files are made by one small server function, `reel/page/api/ar.mjs`, which puts the chosen paint into a ready car. `npm start` runs it too. The camera view does not know where your ground is, so it guesses that you hold the phone 1.5 metres up.
- The prices of the December 2026 car were not out when this was made.

Prices are ex-showroom figures seen in December 2026 and are only examples.

Fonts, places and libraries: see [CREDITS.md](CREDITS.md).
