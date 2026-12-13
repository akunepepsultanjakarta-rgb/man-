# Snoopy Camera UI — Approved Visual Direction

## User-approved reference
The user approved a Snoopy-themed camera UI concept based on the generated portrait reference image in the conversation.

## UI-only scope
- Preserve the live camera preview exactly as provided by the camera app. Do not place Snoopy artwork over the preview surface.
- Preserve captured photos and recorded videos; do not add overlays, filters, watermarks, or decorative artwork to media output.
- Preserve all camera behavior, processing, permissions, settings behavior, zoom behavior, focus, flash, switching cameras, shutter behavior, and mode navigation.
- Restrict changes to visible UI resources: colors, backgrounds, icon artwork, decorative Snoopy/Woodstock assets in UI chrome, and visual styling of existing controls.
- Keep existing view IDs, custom view classes, listeners, stubs, and layout hierarchy wherever possible. Do not remove or rename functional views.

## Visual direction
- Dark, clean, rounded camera controls with white line icons.
- Snoopy and Woodstock decorations only in non-preview UI areas (for example, top chrome and bottom control panel).
- Shutter button may use a paw-print visual treatment only if the existing clickable shutter view and its dimensions/behavior remain intact.
- Keep existing zoom and mode controls functional and recognizable.
- Keep decoration away from touch targets and system navigation areas.
- Maintain contrast, accessibility, and responsive layout across screen sizes.

## Implementation gate
Do not implement or claim an APK build until the original decompiled archive and matching original APK are available for inspection in the active workspace. The repository currently contains the design/audit notes only; no application source or APK has been changed.
