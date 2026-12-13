#!/usr/bin/env python3
"""Apply the full visual Snoopy theme while preserving camera controls and behavior."""
from pathlib import Path
import re
import sys

COLOR_UPDATES = {
    "bottom_bar_background_color": "#FF000000",
    "mode_chip_color": "#FFF7F7F7",
    "mode_chip_ripple_color": "#33FFFFFF",
    "mode_slider_bg_color": "#D9101010",
    "mode_slider_knob_bg_color": "#FFFFFFFF",
    "mode_slider_knob_bg_color_legacy": "#FFFFFFFF",
    "mode_slider_text_color_legacy": "#FFFFFFFF",
    "zoom_seek_bar_background_color": "#D9101010",
    "zoom_seek_bar_stroke_color": "#80FFFFFF",
    "zoom_toggle_button_background_color": "#FFFFFFFF",
    "zoom_slider_text": "#FF171717",
    "zoom_knob_background_color": "#FFFFFFFF",
    "zoom_knob_text_color_new": "#FF171717",
}

PAW_DRAWABLE = """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp"
    android:viewportWidth="48" android:viewportHeight="48">
    <path android:fillColor="#FF514232" android:pathData="M12.8,7.6 C15.3,7.6 17.2,10.1 17.2,13.1 C17.2,16 15.5,18.2 13.2,18.2 C10.9,18.2 9.2,16 9.2,13.1 C9.2,10.1 10.7,7.6 12.8,7.6 Z"/>
    <path android:fillColor="#FF514232" android:pathData="M21.5,4.8 C24,4.5 25.9,7 25.9,10 C25.9,13 24.2,15 22,15 C19.8,15 18.2,12.9 18.2,10 C18.2,7.1 19.5,5 21.5,4.8 Z"/>
    <path android:fillColor="#FF514232" android:pathData="M29.5,5.8 C32.2,5.8 34,8.2 33.8,11.2 C33.6,14 31.9,16 29.7,15.8 C27.5,15.6 26,13.4 26.2,10.6 C26.4,7.9 27.2,5.8 29.5,5.8 Z"/>
    <path android:fillColor="#FF514232" android:pathData="M37,12.2 C39.5,12.6 40.8,15.3 39.8,18.1 C38.9,20.7 36.6,21.8 34.6,20.7 C32.7,19.6 32.2,17 33.3,14.5 C34.3,12.1 35.3,11.9 37,12.2 Z"/>
    <path android:fillColor="#FF514232" android:pathData="M24,19 C19,19 16,22 13,26 C10.5,29.5 10,33 12,36 C14,39 18,40 24,40 C30,40 34,39 36,36 C38,33 37.5,29.5 35,26 C32,22 29,19 24,19 Z"/>
</vector>
"""

PAW_WATERMARK = """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp"
    android:viewportWidth="48" android:viewportHeight="48">
    <path android:fillColor="#66FFFFFF" android:pathData="M12,7 C14.5,7 16.5,9.5 16.5,12.5 C16.5,15 15,17 13,17 C10.8,17 9.2,15 9.2,12.5 C9.2,9.5 10,7 12,7 Z"/>
    <path android:fillColor="#66FFFFFF" android:pathData="M22,4 C24.5,4 26.3,6.5 26.3,9.5 C26.3,12 24.8,14 22.5,14 C20.3,14 18.8,12 18.8,9.5 C18.8,6.5 20,4 22,4 Z"/>
    <path android:fillColor="#66FFFFFF" android:pathData="M32,6 C34.5,6 36.2,8.5 36,11.5 C35.8,14 34.3,16 32,15.8 C29.8,15.6 28.5,13.5 28.7,11 C28.9,8.2 30,6 32,6 Z"/>
    <path android:fillColor="#66FFFFFF" android:pathData="M24,18 C17,18 12,24 12,30 C12,36 17,40 24,40 C31,40 36,36 36,30 C36,24 31,18 24,18 Z"/>
</vector>
"""

SNOOPY_PEEK = """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="120dp" android:height="78dp"
    android:viewportWidth="120" android:viewportHeight="78">
    <path android:fillColor="#FFFFFFFF" android:strokeColor="#FF111111" android:strokeWidth="2"
        android:pathData="M18,65 C14,58 19,45 27,36 C30,19 45,8 65,8 C86,8 101,24 103,46 C108,50 111,56 108,63 L108,76 L13,76 C11,70 13,66 18,65 Z"/>
    <path android:fillColor="#FF151515" android:pathData="M79,11 C91,13 98,27 96,43 C95,56 87,66 77,64 C68,62 67,51 69,36 C70,23 72,14 79,11 Z"/>
    <path android:fillColor="#FF111111" android:pathData="M35,34 C39,30 45,30 49,34 C48,40 42,43 36,40 C33,39 32,36 35,34 Z"/>
    <path android:fillColor="#FF111111" android:pathData="M57,27 C59,25 62,26 63,29 L63,33 C62,35 59,35 58,33 Z"/>
    <path android:fillColor="#FFFFFFFF" android:strokeColor="#FF111111" android:strokeWidth="1.5"
        android:pathData="M18,62 C9,59 4,65 5,71 C6,77 14,79 20,75 C23,79 31,79 35,74 C39,78 48,77 50,71 C52,64 44,59 36,62 C30,57 23,58 18,62 Z"/>
    <path android:fillColor="#FFFFFFFF" android:strokeColor="#FF111111" android:strokeWidth="1.5"
        android:pathData="M76,62 C69,59 62,64 63,71 C64,77 73,79 78,74 C83,79 91,77 93,71 C95,64 87,59 81,62 Z"/>
</vector>
"""

SNOOPY_WOODSTOCK = """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="116dp" android:height="88dp"
    android:viewportWidth="116" android:viewportHeight="88">
    <path android:fillColor="#FFFFFFFF" android:strokeColor="#FF171717" android:strokeWidth="1.8"
        android:pathData="M10,58 C10,43 20,25 39,21 C52,15 71,22 77,35 C82,42 82,52 76,58 C70,66 58,67 48,66 L38,82 L32,66 C21,68 11,65 10,58 Z"/>
    <path android:fillColor="#FF171717" android:pathData="M25,37 C17,42 14,55 20,62 C26,68 34,64 35,56 C37,48 33,39 25,37 Z"/>
    <path android:fillColor="#FF171717" android:pathData="M53,27 C55,25 57,27 57,30 L56,33 C54,35 52,33 52,31 Z"/>
    <path android:fillColor="#FF171717" android:pathData="M64,31 C66,29 68,31 68,34 L67,36 C65,38 63,36 63,34 Z"/>
    <path android:fillColor="#FFFFFFFF" android:strokeColor="#FF171717" android:strokeWidth="1.4"
        android:pathData="M49,58 C45,53 39,55 39,61 C39,66 45,68 49,65 C53,69 60,66 59,61 C58,56 53,55 49,58 Z"/>
    <path android:fillColor="#FFFFD83D" android:strokeColor="#FF5A4611" android:strokeWidth="1.3"
        android:pathData="M88,63 C82,60 81,53 86,49 C90,46 96,48 98,53 C102,49 107,53 106,59 C105,65 99,68 93,67 Z"/>
    <path android:fillColor="#FFFFD83D" android:strokeColor="#FF5A4611" android:strokeWidth="1.2"
        android:pathData="M90,49 L86,39 L94,45 L98,35 L100,47 L108,41 L103,53 Z"/>
    <path android:fillColor="#FF171717" android:pathData="M99,54 C102,52 105,54 104,57 C102,59 100,58 99,57 Z"/>
    <path android:fillColor="#FFFFD83D" android:strokeColor="#FF5A4611" android:strokeWidth="1.1"
        android:pathData="M89,65 L84,73 L91,71 L95,76 L98,68 Z"/>
    <path android:fillColor="#FFB86D7C" android:pathData="M81,11 C76,6 69,10 72,15 C75,19 81,23 81,23 C81,23 89,17 89,12 C89,7 83,6 81,11 Z"/>
    <path android:fillColor="#FF171717" android:pathData="M5,84 L112,84 L112,86 L5,86 Z"/>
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
                r'(<color\b[^>]*\bname="' + re.escape(name) +
                r'"[^>]*>)(.*?)(</color>)', re.DOTALL
            )
            text, count = pattern.subn(lambda m: m.group(1) + value + m.group(3), text)
            if count:
                found.add(name)
                changed = True
        if changed:
            path.write_text(text, encoding="utf-8")
    missing = sorted(set(COLOR_UPDATES) - found)
    if missing:
        raise SystemExit("Warna yang diharapkan tidak ditemukan: " + ", ".join(missing))

def write_drawables(res: Path) -> None:
    target = res / "drawable"
    target.mkdir(parents=True, exist_ok=True)
    for name, xml in {
        "ic_paw_shutter.xml": PAW_DRAWABLE,
        "ic_paw_watermark.xml": PAW_WATERMARK,
        "ic_snoopy_peek.xml": SNOOPY_PEEK,
        "ic_snoopy_woodstock.xml": SNOOPY_WOODSTOCK,
    }.items():
        (target / name).write_text(xml, encoding="utf-8")

def patch_shutter(layout: Path) -> None:
    text = layout.read_text(encoding="utf-8")
    if 'android:id="@+id/snoopy_shutter_paw"' not in text:
        pattern = re.compile(
            r'(<com\.google\.android\.apps\.camera\.ui\.shutterbutton\.ShutterButton\b[^>]*/>)',
            re.DOTALL
        )
        overlay = """
            <ImageView
                android:id="@+id/snoopy_shutter_paw"
                android:layout_gravity="center"
                android:layout_width="22dp"
                android:layout_height="22dp"
                android:src="@drawable/ic_paw_shutter"
                android:tint="#FF171717"
                android:scaleType="centerInside"
                android:clickable="false"
                android:focusable="false"
                android:importantForAccessibility="no"
                android:contentDescription="@null"/>"""
        text, count = pattern.subn(lambda m: m.group(1) + overlay, text, count=1)
        if count != 1:
            raise SystemExit("Komponen ShutterButton tidak ditemukan tepat satu kali.")
    if "ShutterButtonProgressOverlay" not in text:
        raise SystemExit("Overlay progress tombol rana asli tidak ditemukan; patch dibatalkan.")

    # Add small, non-interactive paw accents in the two flexible spaces.
    spacer = '''<FrameLayout
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_weight="1"/>'''
    left = '''<FrameLayout
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_weight="1">
        <ImageView
            android:id="@+id/snoopy_left_paw"
            android:layout_width="18dp"
            android:layout_height="18dp"
            android:layout_gravity="center_vertical|start"
            android:src="@drawable/ic_paw_watermark"
            android:clickable="false"
            android:focusable="false"
            android:importantForAccessibility="no"/>
    </FrameLayout>'''
    right = '''<FrameLayout
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_weight="1">
        <ImageView
            android:id="@+id/snoopy_right_paw"
            android:layout_width="18dp"
            android:layout_height="18dp"
            android:layout_gravity="center_vertical|end"
            android:src="@drawable/ic_paw_watermark"
            android:clickable="false"
            android:focusable="false"
            android:importantForAccessibility="no"/>
    </FrameLayout>'''
    if 'android:id="@+id/snoopy_left_paw"' not in text:
        if text.count(spacer) != 2:
            raise SystemExit("Dua ruang fleksibel bottom bar tidak ditemukan; patch paw dibatalkan.")
        text = text.replace(spacer, left, 1).replace(spacer, right, 1)
    layout.write_text(text, encoding="utf-8")

def patch_camera_decorations(layout: Path) -> None:
    text = layout.read_text(encoding="utf-8")
    if 'android:id="@+id/snoopy_header_decor"' in text:
        return
    capture = re.compile(
        r'(<com\.google\.android\.apps\.camera\.ui\.captureframe\.CaptureFrameUi\b[^>]*/>)',
        re.DOTALL
    )
    overlays = """
        <!-- Decorative only: these ImageViews sit in the preview UI layer, not in the capture pipeline. -->
        <ImageView
            android:id="@+id/snoopy_header_decor"
            android:layout_width="120dp"
            android:layout_height="78dp"
            android:layout_gravity="top|center_horizontal"
            android:layout_marginTop="2dp"
            android:src="@drawable/ic_snoopy_peek"
            android:scaleType="fitCenter"
            android:clickable="false"
            android:focusable="false"
            android:importantForAccessibility="no"
            android:contentDescription="@null"/>
        <ImageView
            android:id="@+id/snoopy_woodstock_decor"
            android:layout_width="116dp"
            android:layout_height="88dp"
            android:layout_gravity="right|center_vertical"
            android:layout_marginRight="8dp"
            android:layout_marginTop="64dp"
            android:src="@drawable/ic_snoopy_woodstock"
            android:scaleType="fitCenter"
            android:clickable="false"
            android:focusable="false"
            android:importantForAccessibility="no"
            android:contentDescription="@null"/>"""
    text, count = capture.subn(lambda m: m.group(1) + overlays, text, count=1)
    if count != 1:
        raise SystemExit("CaptureFrameUi tidak ditemukan; dekorasi preview tidak ditambahkan.")
    layout.write_text(text, encoding="utf-8")

def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Pemakaian: apply_snoopy_ui.py <folder-hasil-decode>")
    root = Path(sys.argv[1]).resolve()
    res = locate_res(root)
    patch_colors(res)
    write_drawables(res)
    bottom = res / "layout" / "bottom_bar_layout.xml"
    camera = res / "layout" / "camera.xml"
    if not bottom.is_file() or not camera.is_file():
        raise SystemExit("Layout kamera utama atau bottom bar tidak ditemukan.")
    patch_shutter(bottom)
    patch_camera_decorations(camera)
    print("Snoopy UI diterapkan: panel hitam, aksen paw, Snoopy/Woodstock, mode dan zoom putih.")
    print("ID, kelas view, dan overlay progress tombol kamera asli dipertahankan.")

if __name__ == "__main__":
    main()
