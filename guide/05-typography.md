# 5. Typography

## Typefaces

| Role | Typeface | Licence | Fallback |
|---|---|---|---|
| The marks | [Zen Maru Gothic](https://fonts.google.com/specimen/Zen+Maru+Gothic) Bold and Black, converted to outlines | SIL OFL 1.1 | None. The mark files need no font. |
| All text | [Atkinson Hyperlegible Next](https://fonts.google.com/specimen/Atkinson+Hyperlegible+Next) | SIL OFL 1.1 | Verdana, then the system sans-serif |
| LaTeX | Atkinson Hyperlegible Next (fontspec) | SIL OFL 1.1 | TeX Gyre Heros |

Use the variable files ([wght], weights 200–800); never the static per-weight files.

Never type the name `htun teza` in a font to imitate the mark. Never type the name as a logo. Use the mark files.
Contact text is the one allowance. See the next section.

## The name as contact text

Contact text is the block of name, role and links on a card front or in an email signature.
In contact text, you may type the name as plain text next to the logo duck.

| Rule | Value |
|---|---|
| Where | Card fronts and email signatures only |
| Mark | The logo duck. The typed name is text, not a mark. |
| Typeface | Atkinson Hyperlegible Next, the text typeface |
| Form | `Htun Teza`, as in running text |
| Wordmark | The wordmark stays the mark. Do not imitate it: no Zen Maru Gothic, no lowercase `htun teza`, no ht join. |
| With the lockup | On a card front with the lockup, do not type the name again. The lockup is the name. An email signature keeps the name as text, because many mail apps block images. |

The duck-only card fronts and the duck-only email signature are single-mark variants.
The main card front is the lockup, see [11. Applications](11-applications.md#business-card).

## Why Atkinson Hyperlegible Next

The Braille Institute designed Atkinson Hyperlegible for low-vision readers.
It gives clear, different shapes to I, l and 1, and to 0 and O.
This matters in tables of codes, identifiers and numbers, which are common in research documents.

## Calm type

Text must look calm and have space around it.
The model is the font page of the Braille Institute, the designer of Atkinson Hyperlegible.

| Item | Rule |
|---|---|
| Weights | Use 400 for text and 700 for titles. Do not use a weight above 700. |
| Letter spacing | Use the default spacing. Do not use negative letter spacing. |
| Title line height | 1.15 for headings on pages and documents. 1.05 for titles inside a box of fixed size, because the box cannot grow. |
| Space below a page title | 0.5 × the title size or more. A title of a card or a list item sits on its own meta line; put the space between the items. |
| Body text on screens | 16 px or more on phones, 18 px or more on larger screens. Line height 1.4 or more. |
| Small text on screens (meta, captions, footers) | 14 px or more. |
| Alignment | Align text to the left, with a ragged right edge. Do not justify text. Do not use automatic hyphenation. |
| Print | Each application sets its sizes. See [11. Applications](11-applications.md). |

Each title and each block of text needs space.
If a box is too full, show less content. Do not make the type tighter or smaller.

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
