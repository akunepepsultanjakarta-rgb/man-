# Snoopy Camera UI — Approved Visual Direction

## User-approved reference
The user approved the Snoopy-themed portrait camera UI reference stored in the conversation Library.

## UI-only scope
- Keep the actual camera preview and capture pipeline intact. Decorative Snoopy/Woodstock artwork may be drawn in the preview UI overlay layer only; it must never be baked into captured photos or recorded video.
- Preserve captured photos and recorded videos without filters, watermarks, or decorative media overlays.
- Preserve all camera behavior, processing, permissions, settings behavior, zoom, focus, flash, camera switching, shutter behavior, and mode navigation.
- Restrict changes to visible UI resources: colors, backgrounds, icon artwork, decorative Snoopy/Woodstock assets in UI chrome, and visual styling of existing controls.
- Keep existing view IDs, custom view classes, listeners, stubs, and functional layout hierarchy. Do not remove or rename functional views.

## Visual direction
- Dark black camera chrome with white line icons and rounded controls.
- Snoopy peeking over the top control bar.
- Snoopy and Woodstock as a small display-only sticker on the preview UI layer, clear of important controls.
- Black bottom control panel with subtle paw-print accents, white camera-switch and thumbnail rings, and a white paw shutter.
- Existing mode and zoom selectors should use white selected states and dark unselected backgrounds.
- Keep decorations non-clickable, away from touch targets and system navigation areas.
- Maintain contrast and responsive layout across screen sizes.

## Implementation gate
Use the original decompiled archive for layout inspection and the matching original APK as the build base. The original APK and camera behavior remain untouched; changes are made on the separate redesign branch.
