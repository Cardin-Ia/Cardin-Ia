# generator

Builds every animated SVG in `../assets` from Python. No JavaScript runs on the profile: each effect is CSS keyframes inside the SVG.

- `hero.py`: about 1,000 particles fly in and form the name, which solidifies, shines and dissolves on a loop.
- `campanile.py`: a point cloud of Sather Tower. Seen through a tilted camera, a point spinning about the vertical axis traces an ellipse, `X = R cos(wt + phi)` and `Y = R sin(A) sin(wt + phi)`, so each axis is one eased CSS animation with its phase set by a negative `animation-delay`. Depth drives the opacity.
- `skills.py`: the same orbit math for the stack chips and the particle globe, plus `stack-list.svg`, every skill sorted into groups.
- `sections.py`: decoding section headers, project cards with a pixel reveal, the `~/now` terminal and the footer wave.

Text is converted to outlines (HarfBuzz shaping, fontTools) so it renders in Geist and Instrument Serif without loading fonts.

```sh
npm i @fontsource/instrument-serif @fontsource/geist-mono @fontsource/geist-sans simple-icons
node icons.mjs > icons.json
pip install fonttools brotli uharfbuzz cairocffi pillow
# the project cards read screenshots from the portfolio repo (the newer projects use generator/shots)
PORTFOLIO_DIR=../../Cardin-Ia.github.io python3 sections.py
python3 hero.py && python3 campanile.py && python3 skills.py
```

The Playwright mark is adapted from [Devicon](https://github.com/devicons/devicon) under the [MIT license](devicon-LICENSE.txt). The Pharos card uses a render of the [original buddy models](https://github.com/Cardin-Ia/pharos/tree/1583376/src/buddies).
