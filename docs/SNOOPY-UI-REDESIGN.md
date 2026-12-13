# Snoopy Camera UI Redesign

## Goal
Match the latest Snoopy reference image while preserving the original camera controls and media pipeline.

## Audited resources
- `res/layout/activity_main.xml`: MainActivityLayout composition and full-screen UI layer.
- `res/layout/camera.xml`: preview and capture overlay. This file must remain free of Snoopy/Woodstock stickers.
- `res/layout/bottom_bar_layout.xml`: original camera switch, shutter, progress overlay, zoom lock and thumbnail controls.
- `res/layout/mode_switcher_layout.xml`, `mode_name.xml`, `mode_slider_layout.xml`: mode labels and mode selection.
- `res/values/colors.xml`, `styles.xml`, `dimens.xml`: colors, theme selection colors and mode label sizing.
- Decompiled `ModeSlider` smali: programmatic mode-label font selection.

## Current UI patch design
- Use actual Snoopy top, Snoopy bottom and Woodstock artwork extracted from the approved reference.
- Add non-interactive decorations in `activity_main.xml` with `custom:gca_box="0"` (full-screen UI layer). Never add these decorations to the preview box (`gca_box="1"`) or `camera.xml`.
- Black bottom control styling, wavy top edge, paw accents and a paw overlay on the existing shutter view.
- Preserve the existing `ShutterButton` and `ShutterButtonProgressOverlay` classes and IDs.
- Set the active mode pill to white with dark text via `Theme.Camera` color attributes.
- Use Google Sans Display for the mode labels and slightly rounded spacing/size.
- Preserve all original camera controls, IDs, listeners, navigation and camera processing.

## Build
- Branch: `snoopy-ui-redesign`
- Workflow: `.github/workflows/build-camera-snoopy.yml`
- Build base: original release asset `v1.0.0/base.apk`.
- A successful CI build verifies compilation and APK signing only; camera behavior and visual placement still require a device test.
