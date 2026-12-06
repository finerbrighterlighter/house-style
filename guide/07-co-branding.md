# 7. Co-branding

Most professional material of Htun Teza belongs to an institution, for example NTNU or Mahidol University.
On that material the institution identity leads.

## Decision

```mermaid
flowchart TD
  Q{"Who owns the material?"}
  Q -->|"An institution"| I["Use the institution template.<br/>Personal mark: optional, one colour, after the institution logo."]
  Q -->|"Htun Teza"| P["Use the house templates.<br/>Wordmark leads. Institution logo follows its own rules."]
  I --> R{"Does the institution allow personal marks?"}
  R -->|"No or unknown"| X["Leave the personal mark out."]
  R -->|"Yes"| Y["Apply the rules below."]
```

## Rules

| Rule | Value |
|---|---|
| Mark next to an institution logo | The wordmark, or the one-colour lockup (`lockup-*-mono-*`) |
| Mark colour next to an institution logo | Black, white, or the institution's own text colour. Never navy. |
| Lead logo on institution material | The institution logo |
| Lead logo on personal material | The lockup or the wordmark |
| Order | Institution logo first (left or top), personal mark after it |
| Minimum gap | 2 x-heights of the personal mark, or the institution's clear space if it is larger |
| Size | The personal mark height is 0.75 × the institution logo height, or less |
| Too small | If the size rule puts the mark under its minimum size, leave the mark out |
| Institution logo | Never change it: no recolour, no crop, no redraw |

Navy is not allowed next to an institution logo, because it can look like a wrong institution colour.

![Co-branding](../assets/wordmark/guide/cobrand.svg)
