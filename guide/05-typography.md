# 5. Typography

## Typefaces

| Role | Typeface | Licence | Fallback |
|---|---|---|---|
| The marks | [Zen Maru Gothic](https://fonts.google.com/specimen/Zen+Maru+Gothic) Bold and Black, converted to outlines | SIL OFL 1.1 | None. The mark files need no font. |
| All text | [Atkinson Hyperlegible Next](https://fonts.google.com/specimen/Atkinson+Hyperlegible+Next) | SIL OFL 1.1 | Verdana, then the system sans-serif |
| LaTeX | Atkinson Hyperlegible Next (fontspec) | SIL OFL 1.1 | TeX Gyre Heros |

Never type the name `htun teza` in a font to imitate the mark. Use the mark files.

## Why Atkinson Hyperlegible Next

The Braille Institute designed Atkinson Hyperlegible for low-vision readers.
It gives clear, different shapes to I, l and 1, and to 0 and O.
This matters in tables of codes, identifiers and numbers, which are common in research documents.

## Web

```css
font-family: "Atkinson Hyperlegible Next", Verdana, sans-serif;
```

## Office and LaTeX

The PowerPoint and Word templates name Atkinson Hyperlegible Next and embed no fonts.
Install the font before you edit them.
Verdana sets wider than Atkinson, so check the line breaks when the fallback is used.

## Misuse

| Picture | Rule |
|---|---|
| ![All caps](../assets/guide/misuse-type-caps.svg) | Do not set titles or body text in capitals. Use sentence case. |
| ![Other typeface](../assets/guide/misuse-type-serif.svg) | Do not set text in another typeface. Use Atkinson Hyperlegible Next or its fallback. |
| ![Grey text](../assets/guide/misuse-type-grey.svg) | Do not set text in light grey. Text needs a contrast of 4.5:1 or more. |
| ![Tight lines](../assets/guide/misuse-type-tight.svg) | Do not set lines too close. Use a line height of 1.4 or more for body text. |

## Name in running text

| Context | Form |
|---|---|
| Running text, signatures | Htun Teza |
| The mark | htun teza (lowercase, mark files only) |
| Citation | Teza H |
