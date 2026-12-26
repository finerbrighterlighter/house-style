# 4. Colour

## Palette

![Colour cards](../assets/guide/colour-cards.svg)

Navy is the primary colour. The table gives the same values as text.

| Name | Hex | RGB | CMYK (coated) | Pantone | Role |
|---|---|---|---|---|---|
| Navy | `#00205B` | 0, 32, 91 | 100, 81, 0, 51 | 281 C | Main mark colour |
| Red | `#BA0C2F` | 186, 12, 47 | 0, 100, 73, 22 | 200 C | Ground only |
| Yellow | `#FFDC00` | 255, 220, 0 | 3, 9, 93, 2 | none | Ground, logo-duck beak |
| Dark | `#0B0E14` | 11, 14, 20 | screen only | none | Dark ground of artwork: slides, charts, wallpapers |
| White | `#FFFFFF` | 255, 255, 255 | 0, 0, 0, 0 | none | Mark on dark or coloured grounds |
| Black | `#000000` | 0, 0, 0 | 0, 0, 0, 100 | none | One-colour print |

The marks are navy, white or black. Red and yellow are ground colours only.
For one-colour black print, use 100 % K only.
Proof the yellow in CMYK, because it has no checked Pantone value.

## Allowed pairs

| Mark on ground | Contrast | Allowed |
|---|---|---|
| Navy on white | 15.47:1 | Yes |
| Navy on yellow | 11.41:1 | Yes |
| White on navy | 15.47:1 | Yes |
| White on red | 6.60:1 | Yes |
| White on dark | 19.32:1 | Yes |
| White on black | 21.00:1 | Yes |
| Navy on red, dark or black | under 3:1 | No |
| White on yellow | 1.36:1 | No |

## Web pages in light and dark

A web page follows the light or dark setting of the device. It has no switch of its own. Print stays light.

| Use | Light | Dark |
|---|---|---|
| Page | `#FFFFFF` | `#0D121C` |
| Quiet block | `#F2F2F2` | `#1A2231` |
| Second quiet block | `#E4E7ED` | `#263146` |
| Text | `#000000` | `#E4E9F2` |
| Title, control border | `#00205B` | `#BFD0F2` |
| Small text | `#555555` | `#A9B4C6` |
| Thin line | `#DDDDDD` | `#36435C` |
| Navy block, and its text | `#00205B`, `#FFFFFF` | `#1D3F85`, `#F2F5FA` |
| Yellow block, and its text | `#FFDC00`, `#00205B` | `#E9C400`, `#00205B` |
| Error, live, "you are here" | `#BA0C2F` | `#FF8593` |

| Rule for dark pages | Reason |
|---|---|
| Each layer on top is one step lighter than the layer below. | A shadow does not show the layers on a dark page. |
| Do not use pure black for the page or pure white for the text. | The page glares less. |
| Navy blocks get lighter, and yellow blocks get darker. | Navy stays visible, and large yellow blocks do not glare. |

The dark palette is for the parts of a page. The marks do not change: use the white mark on a dark page.

## Misuse

| Picture | Rule |
|---|---|
| ![Navy on red](../assets/guide/misuse-colour-navy-on-red.svg) | Do not put a navy mark on red. The contrast is 2.34:1. |
| ![Navy on dark](../assets/guide/misuse-colour-navy-on-dark.svg) | Do not put a navy mark on a dark or black ground. Use the white mark. |
| ![White on yellow](../assets/guide/misuse-colour-white-on-yellow.svg) | Do not put a white mark on yellow. Use the navy mark. |
| ![Red ink](../assets/guide/misuse-colour-red-ink.svg) | Do not make a mark red or yellow. Red and yellow are grounds only. |
| ![Yellow text](../assets/guide/misuse-colour-yellow-text.svg) | Do not set text in yellow on a light ground. Use yellow as a fill, a rule or an underline. |

## Chart palette

Use these colours for data figures in papers, posters and slides.
Slot 1 is a lighter navy, because thin lines in `#00205B` look black on screen.

| Slot | Name | On white | On dark |
|---|---|---|---|
| 1 | Navy | `#1D4DA3` | `#3F71CB` |
| 2 | Orange | `#BC5B02` | `#D6722A` |
| 3 | Plum | `#8E2B6B` | `#AB4785` |
| 4 | Ochre | `#9F7102` | `#BB8603` |
| 5 | Cyan | `#0397BF` | `#049FC9` |
| 6 | Brick | `#9A2A25` | `#B9473F` |

| Data type | Rule |
|---|---|
| Groups with no order | Use the slots in order. Keep one colour per group in all figures. |
| Ordered values | Sequential ramp: light for low, navy for high |
| Values around a midpoint | Diverging ramp: navy below, grey at the midpoint, red above |

Ready-made styles are in `assets/palette/`: `palette.json`, a Matplotlib style (`htunteza.mplstyle`, `htunteza-dark.mplstyle`) and a ggplot2 script (`ggplot2.R`).

![Palette preview](../assets/palette/preview.png)
