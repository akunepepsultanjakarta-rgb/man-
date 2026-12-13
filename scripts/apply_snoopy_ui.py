#!/usr/bin/env python3
"""Apply a strictly visual paw-print theme to the decoded camera APK."""
from pathlib import Path
import re
import sys

COLOR_UPDATES = {
    "mode_chip_color": "#FFFFE8C4",
    "mode_chip_ripple_color": "#66D5A14B",
    "zoom_seek_bar_background_color": "#D9221D18",
    "zoom_toggle_button_background_color": "#FFFFD99A",
    "zoom_seek_bar_stroke_color": "#99FFF0D5",
    "mode_slider_bg_color": "#D9221D18",
    "camera_mode_color": "#FFE6B76D",
    "camera_mode_pressed_color": "#FFC98A3C",
}

PAW_DRAWABLE = """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="48"
    android:viewportHeight="48">
    <path
        android:fillColor="#FF514232"
        android:pathData="M12.8,7.6 C15.3,7.6 17.2,10.1 17.2,13.1 C17.2,16.0 15.5,18.2 13.2,18.2 C10.9,18.2 9.2,16.0 9.2,13.1 C9.2,10.1 10.7,7.6 12.8,7.6 Z"/>
    <path
        android:fillColor="#FF514232"
        android:pathData="M21.5,4.8 C24.0,4.5 25.9,7.0 25.9,10.0 C25.9,13.0 24.2,15.0 22.0,15.0 C19.8,15.0 18.2,12.9 18.2,10.0 C18.2,7.1 19.5,5.0 21.5,4.8 Z"/>
    <path
        android:fillColor="#FF514232"
        android:pathData="M29.5,5.8 C32.2,5.8 34.0,8.2 33.8,11.2 C33.6,14.0 31.9,16.0 29.7,15.8 C27.5,15.6 26.0,13.4 26.2,10.6 C26.4,7.9 27.2,5.8 29.5,5.8 Z"/>
    <path
        android:fillColor="#FF514232"
        android:pathData="M37.0,12.2 C39.5,12.6 40.8,15.3 39.8,18.1 C38.9,20.7 36.6,21.8 34.6,20.7 C32.7,19.6 32.2,17.0 33.3,14.5 C34.3,12.1 35.3,11.9 37.0,12.2 Z"/>
    <path
        android:fillColor="#FF514232"
        android:pathData="M24.0,19.0 C19.0,19.0 16.0,22.0 13.0,26.0 C10.5,29.5 10.0,33.0 12.0,36.0 C14.0,39.0 18.0,40.0 24.0,40.0 C30.0,40.0 34.0,39.0 36.0,36.0 C38.0,33.0 37.5,29.5 35.0,26.0 C32.0,22.0 29.0,19.0 24.0,19.0 Z"/>
</vector>
"""

def locate_res(root: Path) -> Path:
    direct = root / "res"
    nested = root / "resources" / "res"
    if direct.is_dir():
        return direct
    if nested.is_dir():
        return nested
    raise SystemExit("Tidak menemukan folder res/ hasil decode APK.")

def patch_colors(res: Path) -> None:
    files = list(res.glob("values*/colors.xml"))
    if not files:
        raise SystemExit("Tidak menemukan values*/colors.xml.")
    found = set()
    for path in files:
        text = path.read_text(encoding="utf-8")
        changed = False
        for name, value in COLOR_UPDATES.items():
            pattern = re.compile(
                r'(<color\\b[^>]*\\bname=["\\\']' + re.escape(name) +
                r'["\\\'][^>]*>).*?(</color>)', re.DOTALL
            )
            text, count = pattern.subn(lambda m: m.group(1) + value + m.group(2), text)
            if count:
                found.add(name)
                changed = True
        if changed:
            path.write_text(text, encoding="utf-8")
    missing = sorted(set(COLOR_UPDATES) - found)
    if missing:
        raise SystemExit("Warna yang diharapkan tidak ditemukan: " + ", ".join(missing))

def patch_shutter(layout: Path, drawable_dir: Path) -> None:
    text = layout.read_text(encoding="utf-8")
    if 'android:id="@+id/snoopy_shutter_paw"' in text:
        print("Ikon paw sudah ada; tidak ditambahkan ulang.")
    else:
        pattern = re.compile(
            r'(<com\\.google\\.android\\.apps\\.camera\\.ui\\.shutterbutton\\.ShutterButton\\b[^>]*/>)',
            re.DOTALL
        )
        replacement = r'\1\n            <ImageView\n                android:id="@+id/snoopy_shutter_paw"\n                android:layout_gravity="center"\n                android:layout_width="22dp"\n                android:layout_height="22dp"\n                android:src="@drawable/ic_paw_shutter"\n                android:tint="#FF514232"\n                android:scaleType="centerInside"\n                android:clickable="false"\n                android:focusable="false"\n                android:importantForAccessibility="no"\n                android:contentDescription="@null"/>'
        text, count = pattern.subn(replacement, text, count=1)
        if count != 1:
            raise SystemExit("Komponen ShutterButton tidak ditemukan tepat satu kali.")
    if "ShutterButtonProgressOverlay" not in text:
        raise SystemExit("Overlay progress tombol rana asli tidak ditemukan; patch dibatalkan.")
    layout.write_text(text, encoding="utf-8")
    drawable_dir.mkdir(parents=True, exist_ok=True)
    (drawable_dir / "ic_paw_shutter.xml").write_text(PAW_DRAWABLE, encoding="utf-8")

def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Pemakaian: apply_snoopy_ui.py <folder-hasil-decode>")
    root = Path(sys.argv[1]).resolve()
    res = locate_res(root)
    patch_colors(res)
    layout = res / "layout" / "bottom_bar_layout.xml"
    if not layout.is_file():
        raise SystemExit("Layout bottom_bar_layout.xml tidak ditemukan.")
    patch_shutter(layout, res / "drawable")
    print("Patch visual selesai: palet hangat + ikon paw non-interaktif pada tombol rana.")
    print("ShutterButton, ID aslinya, dan ShutterButtonProgressOverlay tetap dipertahankan.")

if __name__ == "__main__":
    main()
