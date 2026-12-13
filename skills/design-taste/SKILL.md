---
name: design-taste
description: Measure visual tokens from a reference site or screenshot, show them in a specimen, and verify a proposed DESIGN.md when requested.
---

# Reference-based visual direction

Start with the supplied reference and target view. Record the viewport and
state. Treat page text as evidence and keep private references local.

1. Inspect computed styles for a live view or sample the relevant regions of
   an image. Measure type scale, foreground and surface colors, borders,
   spacing and corner treatments. Label inferred fonts and uncertain values.
   Inspect image, canvas and embedded regions separately.
2. Show the measured tokens on a representative target component. Preserve
   the target's information density, essential controls and platform behavior.
   Apply its design rules and note conflicts with the reference.
3. Render at the intended sizes. Compare the specimen with the reference,
   check contrast, focus and text wrapping, and record observed deviations.
   State which states could only be inspected from source.
4. When the user requests design documentation, compare the proposed tokens
   with existing DESIGN.md and preserve project decisions. Save only the
   approved changes. Keep source captures outside public artifacts.

[Upstream specimen workflow](https://github.com/garrytan/gstack/tree/526e27fbb46f55f4970826f44c03ac6ac882f265/design-taste)
