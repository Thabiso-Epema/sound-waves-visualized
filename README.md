# Seeing Sound: better pictures of sound waves

**[▶ Open the interactive page](https://carefulcamel61097.github.io/sound-waves-visualized/)**: standing sound waves, harmonics and pressure, animated.

![First harmonic: pockets of air in a room with two walls](docs/gifs/harmonic_1.gif)

Most pictures used to explain sound are misleading. Some of them point you toward the opposite of what is really happening.

This project makes simple animations that show what air actually does when sound passes through it. Every animation can be exported as a GIF, and the finished ones are collected on a GitHub Pages site.

## The problem with the usual pictures

Sound is often drawn as a wiggly sine curve going up and down, like a wave on a rope. That picture causes problems:

- **It looks sideways (transverse).** Sound in air is a *longitudinal* wave. The air moves back and forth along the direction the sound travels, not up and down. The height of the usual curve is not a height at all: it is a graph of pressure, or of how far the air has shifted, plotted on a vertical axis.
- **It suggests the air travels with the sound.** It doesn't. Each bit of air jiggles around one spot and stays there. What travels is the *pattern*: the regions where the air is squeezed together or spread out.
- **Standing-wave diagrams in tubes are easy to misread.** A drawing of a pipe usually shows either *displacement* (how far the air moves) or *pressure*, and often doesn't say which. The two are swapped: where the air moves the most, the pressure barely changes, and where the pressure changes the most, the air hardly moves. Read the diagram the wrong way and you get exactly the wrong idea.

## The idea: a one-dimensional room full of pockets of air

Picture a long, thin room, like the inside of a tube. We fill it with small dots, and each dot is a **pocket of air**.

- Each pocket of air moves only **left and right**, back and forth around its own home position.
- Nothing tells the pockets to "make dense regions". Density is never drawn directly. It shows up on its own wherever pockets happen to crowd together or spread apart.

If the crowding is easy to see, the animation shows the real physics directly: a pattern of squeezed and stretched air moving through the room while the air itself stays put.

Graphs drawn above the room, in sync with it, help connect the pictures:

- a few pockets get their own colour, so you can follow them in the room and on every graph
- the familiar sine-curve graph, showing what that curve really means: how far each pocket has moved
- a pressure (density) graph, showing where the air is squeezed or spread out

### An honest note about pockets of air

Real air molecules are not calm. They zoom around randomly at roughly the speed of sound and bump into each other all the time. The back-and-forth motion caused by an ordinary sound is tiny next to that. So a dot here is **not a molecule**. Think of it as a small pocket of air: the average position of a small cloud of molecules. The randomness is left out on purpose so the sound's motion is visible. The exaggeration is stated wherever it matters.

## Topics to cover

We'll work through these step by step, starting with:

- a single pulse travelling through the room
- a continuous travelling wave (frequency, wavelength, speed)
- reflection from a closed end and from an open end
- standing waves: nodes and antinodes, for both displacement and pressure
- harmonics in tubes that are open at both ends, closed at both ends, or closed at one end
- resonance: why pushing at the right frequency builds a big response

The final list will grow as the explanations are written and reviewed.

## How the visuals are made

The animations are written in **Python**:

- **NumPy** calculates where every pocket of air is in each frame. Each animation is a short, readable formula or simulation.
- **Matplotlib** or **Pillow** draws the frames and saves them as **GIFs** (and optionally MP4).

The website draws the same animations live in the browser (JavaScript on a canvas), so readers can switch harmonics and the text can sit between the graphs. The Python GIFs are for places a web page can't go: this README, slides and chat.

## Project layout

```
Waves/
├── README.md          this file
├── visuals/           Python scripts, one per animation
└── docs/              GitHub Pages site
    ├── index.html     interactive explanation page
    └── gifs/          generated GIFs
```

## Status

Done: standing waves in a room with two walls (harmonics 1–4). Next topics are listed in [TOPICS.md](TOPICS.md).

## Keywords

Sound waves, standing waves, longitudinal waves, harmonics, resonance, acoustics, air pressure, displacement, pressure nodes and antinodes, closed tube, physics visualization, Python animation.
