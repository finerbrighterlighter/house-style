# 6. Layout

## Grid

Put the mark in a corner, normally the top left.
Use an asymmetric thirds grid: the left third holds the mark and the titles, and the right two thirds hold the content.

## Placement by medium

| Medium | Mark | Form | Position | Mark width |
|---|---|---|---|---|
| Title slide 16:9 (1920 × 1080) | Lockup | Stacked | Top left | 320 px |
| Other slides 16:9 | Wordmark | Crop tile | Top left corner | 96 px square |
| A0 poster (841 × 1189 mm) | Lockup | Single line | Top left | 210 mm (1/4 of the width) |
| A4 letter or CV | Lockup | Single line | Top left | 50 mm |
| Card front 85 × 55 mm | Lockup | Single line | Top left | 45 mm |
| Card back | Wordmark | Crop tile, white on navy | Full bleed | Fills the card |

The margin from the page edge is 2 x-heights of the mark. Cards keep a 4 mm safe margin and a 3 mm bleed.

The figures below come from the wordmark guide. Put the lockup in the place of the wordmark.

![Slide](../assets/wordmark/guide/composition-slide.svg)

![Poster](../assets/wordmark/guide/composition-poster.svg)

![Card](../assets/wordmark/guide/composition-card.svg)

## Controls on screens

A control is a part of a screen that the user selects or types into: a button, a search field, a filter chip.
A control is raised. All other shapes are square and flat.

| Property | Rule |
|---|---|
| Corners | 4 px radius on controls and topic tags. Tiles, photos and blocks have square corners. |
| Shadow | A hard shadow with no blur, 4 px below and to the left (3 px on chips). Only controls have a shadow. |
| Shadow colour | The text colour of the ground: navy on white and yellow, pale navy `#CFDBF2` on navy and on the dark screen ground. |
| On or pressed | The control moves into its shadow, and the shadow goes. |
| Size | 40 px high or more; 44 px or more on touch screens. |
| Space | 12 px or more between stacked controls, so that each shadow stays clear. |

Exceptions: split-flap cells (rounded, with a soft shadow) and round dots.

## Templates

| Template | File |
|---|---|
| Slides, light | `assets/templates/slides-light.pptx` |
| Slides, dark | `assets/templates/slides-dark.pptx` |
| Letterhead | `assets/templates/letterhead.docx`, `letterhead.pdf` |
| A0 poster | `assets/templates/poster-a0.pdf` |
| Beamer example | `assets/templates/beamer-example.pdf` |

Use these templates only for material you own.
For an institution talk or poster, use the institution template. See [7. Co-branding](07-co-branding.md).
