# Six gears showroom

A car showroom you can scroll: six colours, a light tunnel, an evening road and a showroom, then the same car in live 3D. The car was modelled in Blender by scripts. The page is plain JavaScript with three.js.

**Open it: https://six-gears-showroom.vercel.app**

> Unofficial fan project. Not linked to Volkswagen. The car is a Virtus Topline (the shape sold before the December 2026 facelift), modelled from public photos, with a plain badge instead of the logo. Volkswagen, Virtus, Topline and TSI are names that belong to Volkswagen and are used here only to say which car this is.

![Twelve moments from the reel](docs/reel.jpg)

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
- Turn the car in 3D, change its paint, switch on the lamps, watch the wheels turn, and take a photo.
- Compare the Topline with the other versions.
- On a phone, place the car in your driveway (Quick Look on iPhone, Scene Viewer on Android).

## How the film scrolls smoothly

The film has 1,260 pictures. Loading them as separate files was too slow, so `reel/film.py` packs them as H.264 in small parts and `reel/page/film.js` unpacks them with the browser's `VideoDecoder`. A small version of the whole film loads first and a sharp one takes over. Every eighth picture stands on its own, so the page can jump anywhere. Browsers without `VideoDecoder` get separate pictures from `reel/page/fs/`.

In Chrome at phone size on a slowed connection, the live page went from about 4 new pictures a second to about 58.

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
| `compare/` | Real photo beside our model |

## Make it again

This part was written on a Mac with an M4 Pro, for Blender 5.3. It also needs ffmpeg, Google Chrome, and Python with numpy and Pillow. If Blender is somewhere else, set `BLENDER` to its path. Every command starts in the main folder.

1. Install the tools, then build the car and render one picture of it:

```bash
npm install
```

```bash
./go.sh "body lamp nose wheel inner side back tail detail cabin" car.png 64
```

2. Work out clean reflections for the paint:

```bash
reel/run.sh fair && python3 reel/fairfit.py
```

3. Render the four film sets (this takes hours; steps 3 and 6 make about 5 GB of pictures), then pack them for the page:

```bash
reel/all.sh && python3 reel/film.py && python3 reel/shrink.py
```

4. Take the car out for the live 3D view. `DRAFT=1.6` makes lighter wheels, so the file stays near 7 MB instead of 9:

```bash
DRAFT=1.6 ./go.sh wheel
```

```bash
cd site3d && ../reel/run.sh ../site3d/export && python3 repair.py && node pack.mjs && node ar.mjs && npm run studio
```

5. Record the page and make the sound:

```bash
cd reel && node shoot.mjs 0 1260 && node caption.mjs && python3 sound.py sound.wav
```

6. Film the laptop and join the reel:

```bash
cd reel && ./all.sh desk && ./edit.sh
```

Render one set at a time. Two Blender renders at once can use up the graphics memory.

## Not in it yet

- A full cabin and engine bay, real driving scenes, and the December 2026 facelift.
- Tests on real phones. It was tested in Chrome and in Safari's engine on a Mac.

Prices are ex-showroom figures seen in December 2026 and are only examples.

Fonts, places and libraries: see [CREDITS.md](CREDITS.md).
