# Snoopy Camera UI — Approved Visual Direction

## Reference
The approved reference is the latest generated portrait screenshot, with Snoopy peeking over the top black bar and Snoopy/Woodstock resting at the wavy edge of the lower black control panel.

## Visual requirements
- Top Snoopy artwork sits inside the top UI chrome, centered, with the existing settings/chevron/more controls retained.
- Use the exact extracted Snoopy and Woodstock artwork from the reference, not substitute sketches.
- Bottom UI is a black panel with a curved/wavy upper edge, subtle white paw accents, white camera-switch/thumbnail rings and a white paw shutter.
- Mode labels use the rounded Google Sans Display appearance. The active mode is a white pill with dark text; inactive labels are white on black.
- Zoom selector uses the same black-and-white visual language.
- Keep the central camera preview clear. Decorative images must never be added to the capture overlay or baked into photos/videos.

## Preserve behavior
- Keep the camera preview, photo/video output, camera switch, shutter, zoom, focus, flash, settings and mode navigation behavior unchanged.
- Keep original functional view IDs, custom view classes, listeners, stubs and control hierarchy.
- All new artwork views must be decorative, non-clickable and non-focusable.
- Only resource/layout styling and display-only decoration assets may change.
- Work on the separate `snoopy-ui-redesign` branch and build from the original `base.apk`.
