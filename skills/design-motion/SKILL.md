---
name: design-motion
description: Implement and verify motion in product controls and web pages, or export a looping study from an approved frame.
---

# Design motion

## Product and website motion

Read the component and the project motion rules. Identify the trigger, purpose,
and frequency. Keep high-frequency keyboard paths immediate. For a popover,
anchor the transition at its trigger, allow interruption, and restore focus
on dismissal. Keep content visible before script execution. Respect reduced
motion and restrict hover effects to devices that support them.

Check keyboard operation, rapid retriggering and intermediate frames at slow
speed. Verify placement, clipping and continuity at the target size. Report
which states you could observe.

## Showcase loops

Start with the approved still, target dimensions, and one interaction to show.
Use the source design or running view to match type, imagery, layout, and
clipping. Check a render at the target size before adding motion.

1. Pick the elements that move and define the resting frame, transition, hold,
   and return. Keep the background fixed. Content must be readable with motion
   disabled and before scripts run.
2. Drive capture from a deterministic clock. Save the reference still and a
   contact sheet with the opening, peak, resting and loop-boundary frames.
3. Compare the first frame with the frame one cycle later. Check the empty
   interval for drift, the resting frame against the reference, and the pixels
   outside the moving region for overflow. Inspect the contact sheet for pops.
4. Export the requested format after those checks pass or the user accepts a
   named exception. Report actual dimensions, duration, frame rate, and files.
   If capture or encoding is unavailable, report the missing step and ask
   before substituting a different deliverable.

[Upstream workflow and capture contract](https://github.com/garrytan/gstack/tree/526e27fbb46f55f4970826f44c03ac6ac882f265/design-motion)
