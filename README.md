# Six gears showroom

A car showroom you can scroll: six colours, a light tunnel, an evening road and a showroom, then the same car in live 3D, with a cabin to sit in, an engine under the bonnet, and four roads to drive. The car was modelled in Blender by scripts. The page is plain JavaScript with three.js.

**Open it: https://six-gears-showroom.vercel.app**

> Unofficial fan project. Not linked to Volkswagen. The car is a Virtus Topline, with both the face sold from 2022 and the one shown in December 2026, modelled from public photos, with a plain badge instead of the logo. Volkswagen, Virtus, Topline and TSI are names that belong to Volkswagen and are used here only to say which car this is.

![Twelve moments from the reel](docs/reel.jpg)

![The cabin, the engine bay and the four roads, as they look in the browser](docs/live.jpg)

The 42-second reel, with sound, is in the [latest release](../../releases/latest).

## Run the page

You need [Node.js](https://nodejs.org) 22 or newer.

```bash
npm start
```

Then open http://localhost:5320. Everything the page needs is in `reel/page/`, so nothing has to be installed or built first.

## What you can do on the page

- Scroll through the film, or click the six gears to change colour.
- Pick a car in the showroom and read its details.
- Turn the car in 3D, change its paint, switch on the lamps, and take a photo.
- Switch between the 2022 face and the one shown in December 2026.
- Tap a door to open it. Sit in the driver's seat or the back seat, and look under the bonnet and in the boot.
- Drive four roads: a city in the rain, monsoon hills, a coast at sunset, and Dubai. There are four cameras, a slower and a faster button, and sound if you want it.
- Compare the Topline with the other versions.
- On a phone, place the car in your driveway (Quick Look on iPhone, Scene Viewer on Android).

## How the film scrolls smoothly

The film has 1,260 pictures. Loading them as separate files was too slow, so `reel/film.py` packs them as H.264 in small parts and `reel/page/film.js` unpacks them with the browser's `VideoDecoder`. A small version of the whole film loads first and a sharp one takes over. Every eighth picture stands on its own, so the page can jump anywhere. Browsers without `VideoDecoder` get separate pictures from `reel/page/fs/`.

In Chrome at phone size on a slowed connection, the live page went from about 4 new pictures a second to about 58.

## How the live 3D stays smooth

- Phones get a lighter car (about 360,000 triangles instead of 1.2 million) and lighter roads.
- The light on the walls, the ground and the cabin is worked out once in Blender and stored in the files, so the browser does not have to.
- The cabin, the engine bay, the new face and each road load only when they are needed.
- If pictures start to come late, the page lowers its sharpness a little until they are on time again.

On a MacBook Pro with an M4 Pro, all four roads and all cameras measured 62 to 63 pictures a second, in a 1440 x 860 window drawn at 2489 x 1486 and with the phone version at phone size. `node site3d/pace.mjs 1440 860 city hills coast dubai` measures it again.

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
| `site3d/world/` | Builds the four roads and works out their light |
| `site3d/drive/` | Drives the car along them: road, rain, mirrors, traffic and sound |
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
cd site3d && ../reel/run.sh ../site3d/export && python3 repair.py && node pack.mjs && node ar.mjs && node ar.mjs new
```

5. Build the cabin and engine bay for the live view, then the roads (`city`, `hills`, `coast`, `dubai`). The roads need the Poly Haven files named in [CREDITS.md](CREDITS.md) in `renders/polyhaven/`. `site3d/world/trees.py` makes the pictures of the trees first, and `site3d/world/traffic.py` with `site3d/pack-traffic.mjs` makes the other traffic; each file says at the top how to run it:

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

To press every button and check many window sizes, start the page with `npm start`, then:

```bash
cd site3d && node page.mjs /tmp/page 1440 860 && node page.mjs /tmp/phone 390 760 && node sizes.mjs /tmp/size
```

Render one set at a time. Two Blender renders at once can use up the graphics memory.

## Good to know

- The film and the reel show the 2022 face. The live 3D has both.
- It has not been tested on real phones yet, only at phone sizes in Chrome and in Safari's engine on a Mac.
- Driving is a relaxed cruise, not a simulator: you choose the road, the camera and the speed, and the car steers itself.
- On Android, "See it in your driveway" shows the new face in Sapphire Blue only. iPhones show any paint.
- The prices of the December 2026 car were not out when this was made.

Prices are ex-showroom figures seen in December 2026 and are only examples.

Fonts, places and libraries: see [CREDITS.md](CREDITS.md).
