#!/usr/bin/env python3
"""Apply the reference-matched Snoopy UI without changing camera behavior."""
from pathlib import Path
import re
import shutil
import sys

COLORS = {
    "bottom_bar_background_color": "#FF000000",
    "main_layout_background_color": "#FF000000",
    "camera_mode_color": "#FFFFFFFF",
    "camera_mode_pressed_color": "#FFECECEC",
    "camera_mode_idle_color": "#FFFFFFFF",
    "mode_chip_color": "#FFFFFFFF",
    "mode_chip_ripple_color": "#40FFFFFF",
    "mode_slider_bg_color": "#FF000000",
    "mode_slider_bg_color_legacy": "#FF000000",
    "mode_slider_knob_bg_color": "#FFFFFFFF",
    "mode_slider_knob_bg_color_legacy": "#FFFFFFFF",
    "mode_slider_text_color_legacy": "#FFFFFFFF",
    "zoom_seek_bar_background_color": "#E6101010",
    "zoom_seek_bar_stroke_color": "#80FFFFFF",
    "zoom_toggle_button_background_color": "#FFFFFFFF",
    "zoom_toggle_button_background_color_legacy": "#FFFFFFFF",
    "zoom_toggle_bar_text_color": "#FFFFFFFF",
    "zoom_slider_text": "#FF171717",
    "zoom_knob_background_color": "#FFFFFFFF",
    "zoom_knob_text_color_new": "#FF171717",
}

PAW_SHUTTER = """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp" android:viewportWidth="48" android:viewportHeight="48">
    <path android:fillColor="#FF171717" android:pathData="M12.8,7.6 C15.3,7.6 17.2,10.1 17.2,13.1 C17.2,16 15.5,18.2 13.2,18.2 C10.9,18.2 9.2,16 9.2,13.1 C9.2,10.1 10.7,7.6 12.8,7.6 Z"/>
    <path android:fillColor="#FF171717" android:pathData="M21.5,4.8 C24,4.5 25.9,7 25.9,10 C25.9,13 24.2,15 22,15 C19.8,15 18.2,12.9 18.2,10 C18.2,7.1 19.5,5 21.5,4.8 Z"/>
    <path android:fillColor="#FF171717" android:pathData="M29.5,5.8 C32.2,5.8 34,8.2 33.8,11.2 C33.6,14 31.9,16 29.7,15.8 C27.5,15.6 26,13.4 26.2,10.6 C26.4,7.9 27.2,5.8 29.5,5.8 Z"/>
    <path android:fillColor="#FF171717" android:pathData="M37,12.2 C39.5,12.6 40.8,15.3 39.8,18.1 C38.9,20.7 36.6,21.8 34.6,20.7 C32.7,19.6 32.2,17 33.3,14.5 C34.3,12.1 35.3,11.9 37,12.2 Z"/>
    <path android:fillColor="#FF171717" android:pathData="M24,19 C19,19 16,22 13,26 C10.5,29.5 10,33 12,36 C14,39 18,40 24,40 C30,40 34,39 36,36 C38,33 37.5,29.5 35,26 C32,22 29,19 24,19 Z"/>
</vector>"""

PAW_WHITE = PAW_SHUTTER.replace("#FF171717", "#FFFFFFFF").replace("24dp", "18dp")

PANEL_WAVE = """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="480dp" android:height="32dp" android:viewportWidth="480" android:viewportHeight="32">
    <path android:fillColor="#FF000000" android:pathData="M0,18 C15,5 34,5 49,18 C61,29 77,29 91,17 C108,5 125,6 142,18 C158,29 175,29 192,17 C209,6 225,5 241,18 C258,31 275,29 290,17 C307,5 323,6 340,18 C356,30 374,29 390,17 C407,5 425,6 441,18 C455,29 469,27 480,17 L480,32 L0,32 Z"/>
</vector>"""

def need(condition, message):
    if not condition:
        raise SystemExit(message)

def patch_colors(res):
    files = list(res.glob("values*/colors.xml"))
    need(files, "Tidak menemukan values*/colors.xml.")
    found = set()
    for path in files:
        data = path.read_text(encoding="utf-8")
        changed = False
        for name, value in COLORS.items():
            pattern = re.compile(r'(<color\b[^>]*\bname="' + re.escape(name) + r'"[^>]*>)(.*?)(</color>)', re.S)
            data, count = pattern.subn(lambda m: m.group(1) + value + m.group(3), data)
            if count:
                found.add(name)
                changed = True
        if changed:
            path.write_text(data, encoding="utf-8")
    required = {"bottom_bar_background_color", "main_layout_background_color", "camera_mode_color",
                "camera_mode_pressed_color", "mode_slider_bg_color", "mode_slider_knob_bg_color",
                "zoom_seek_bar_background_color", "zoom_toggle_button_background_color"}
    need(required <= found, "Warna penting tidak ditemukan: " + ", ".join(sorted(required - found)))

def write_assets(res, repo_root):
    nodpi = res / "drawable-nodpi"
    nodpi.mkdir(parents=True, exist_ok=True)
    for name in ("snoopy_top.webp", "snoopy_bottom.webp", "woodstock.webp"):
        src = repo_root / "assets" / name
        need(src.is_file(), f"Aset tidak ditemukan: {src}")
        shutil.copyfile(src, nodpi / name)
    draw = res / "drawable"
    draw.mkdir(parents=True, exist_ok=True)
    (draw / "ic_paw_shutter.xml").write_text(PAW_SHUTTER, encoding="utf-8")
    (draw / "ic_paw_side.xml").write_text(PAW_WHITE, encoding="utf-8")
    (draw / "snoopy_panel_wave.xml").write_text(PANEL_WAVE, encoding="utf-8")

def patch_shutter(path):
    data = path.read_text(encoding="utf-8")
    if 'android:id="@+id/snoopy_shutter_paw"' not in data:
        pattern = re.compile(r'(<com\.google\.android\.apps\.camera\.ui\.shutterbutton\.ShutterButton\b[^>]*/>)', re.S)
        overlay = """
            <ImageView android:id="@+id/snoopy_shutter_paw"
                android:layout_gravity="center" android:layout_width="24dp" android:layout_height="24dp"
                android:src="@drawable/ic_paw_shutter" android:scaleType="centerInside"
                android:clickable="false" android:focusable="false" android:importantForAccessibility="no"
                android:contentDescription="@null"/>"""
        data, count = pattern.subn(lambda m: m.group(1) + overlay, data, count=1)
        need(count == 1, "ShutterButton asli tidak ditemukan tepat satu kali.")
    need("ShutterButtonProgressOverlay" in data, "ShutterButtonProgressOverlay asli tidak ditemukan.")
    path.write_text(data, encoding="utf-8")

def patch_activity_main(path):
    data = path.read_text(encoding="utf-8")
    if 'android:id="@+id/snoopy_decor_layer"' in data:
        return
    root = "</com.google.android.apps.camera.ui.views.MainActivityLayout>"
    need(root in data, "Root MainActivityLayout tidak ditemukan.")
    # gca_box=0 maps to the full-screen UI region. Never add decorations to camera.xml or preview box=1.
    layer = """
    <FrameLayout android:id="@+id/snoopy_decor_layer"
        android:layout_width="match_parent" android:layout_height="match_parent"
        android:clickable="false" android:focusable="false" android:importantForAccessibility="no"
        android:clipChildren="false" android:clipToPadding="false" android:elevation="24dp" custom:gca_box="fullScreen">
        <ImageView android:id="@+id/snoopy_top_decor" android:layout_width="155dp" android:layout_height="76dp"
            android:layout_gravity="top|center_horizontal" android:src="@drawable/snoopy_top" android:scaleType="fitCenter"
            android:clickable="false" android:focusable="false" android:importantForAccessibility="no" android:contentDescription="@null"/>
        <ImageView android:id="@+id/snoopy_panel_wave_decor" android:layout_width="match_parent" android:layout_height="32dp"
            android:layout_gravity="bottom" android:layout_marginBottom="180dp" android:src="@drawable/snoopy_panel_wave"
            android:scaleType="fitXY" android:clickable="false" android:focusable="false" android:importantForAccessibility="no"/>
        <ImageView android:id="@+id/snoopy_bottom_decor" android:layout_width="112dp" android:layout_height="72dp"
            android:layout_gravity="bottom|right" android:layout_marginRight="2dp" android:layout_marginBottom="180dp"
            android:src="@drawable/snoopy_bottom" android:scaleType="fitCenter"
            android:clickable="false" android:focusable="false" android:importantForAccessibility="no" android:contentDescription="@null"/>
        <ImageView android:id="@+id/woodstock_bottom_decor" android:layout_width="47dp" android:layout_height="52dp"
            android:layout_gravity="bottom|left" android:layout_marginLeft="22dp" android:layout_marginBottom="180dp"
            android:src="@drawable/woodstock" android:scaleType="fitCenter"
            android:clickable="false" android:focusable="false" android:importantForAccessibility="no" android:contentDescription="@null"/>
        <ImageView android:id="@+id/snoopy_paw_decor_1" android:layout_width="18dp" android:layout_height="18dp"
            android:layout_gravity="bottom|left" android:layout_marginLeft="0dp" android:layout_marginBottom="180dp"
            android:src="@drawable/ic_paw_side" android:alpha="0.9" android:clickable="false" android:focusable="false" android:importantForAccessibility="no"/>
        <ImageView android:id="@+id/snoopy_paw_decor_2" android:layout_width="18dp" android:layout_height="18dp"
            android:layout_gravity="bottom|left" android:layout_marginLeft="108dp" android:layout_marginBottom="180dp"
            android:src="@drawable/ic_paw_side" android:alpha="0.9" android:clickable="false" android:focusable="false" android:importantForAccessibility="no"/>
        <ImageView android:id="@+id/snoopy_paw_decor_3" android:layout_width="18dp" android:layout_height="18dp"
            android:layout_gravity="bottom|right" android:layout_marginRight="108dp" android:layout_marginBottom="180dp"
            android:src="@drawable/ic_paw_side" android:alpha="0.9" android:clickable="false" android:focusable="false" android:importantForAccessibility="no"/>
        <ImageView android:id="@+id/snoopy_paw_decor_4" android:layout_width="18dp" android:layout_height="18dp"
            android:layout_gravity="bottom|right" android:layout_marginRight="0dp" android:layout_marginBottom="180dp"
            android:src="@drawable/ic_paw_side" android:alpha="0.9" android:clickable="false" android:focusable="false" android:importantForAccessibility="no"/>
    </FrameLayout>
"""
    path.write_text(data.replace(root, layer + root), encoding="utf-8")

def patch_theme(path):
    data = path.read_text(encoding="utf-8")
    pattern = re.compile(r'(<style\s+name="Theme\.Camera"[^>]*>)(.*?)(</style>)', re.S)
    match = pattern.search(data)
    need(match, "Style Theme.Camera tidak ditemukan.")
    body = match.group(2)
    for name, value in {"colorSecondary": "#FFFFFFFF", "colorOnSecondary": "#FF171717"}.items():
        item = re.compile(r'<item\s+name="' + name + r'">.*?</item>', re.S)
        replacement = f'<item name="{name}">{value}</item>'
        body = item.sub(replacement, body, count=1) if item.search(body) else body + "\n        " + replacement
    path.write_text(data[:match.start()] + match.group(1) + body + match.group(3) + data[match.end():], encoding="utf-8")

def patch_fonts(res, root):
    classes = list(root.glob("smali*/com/google/android/apps/camera/ui/modeslider/ModeSlider.smali"))
    need(classes, "ModeSlider.smali tidak ditemukan.")
    total = 0
    for path in classes:
        data = path.read_text(encoding="utf-8")
        # Apktool's smali inlines R.font IDs as integer constants. public.xml:
        # google_sans_medium_compat = 0x7f090006; google_sans_display = 0x7f090003.
        data, count = re.subn(r'(?<![0-9a-fA-F])0x7f090006\b', '0x7f090003', data)
        if count:
            path.write_text(data, encoding="utf-8")
            total += count
    need(total, "Referensi font ModeSlider tidak ditemukan.")
    for name, old, new in (
        ("mode_name.xml", "@font/google_sans_medium", "@font/google_sans_display"),
        ("mode_switcher_layout.xml", "@font/google_sans_text_medium", "@font/google_sans_display"),
    ):
        path = res / "layout" / name
        if path.is_file():
            path.write_text(path.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")
    dimens = res / "values" / "dimens.xml"
    if dimens.is_file():
        data = dimens.read_text(encoding="utf-8")
        data = re.sub(r'(<dimen\s+name="mode_slider_mode_text_size">).*?(</dimen>)', r'\g<1>14dp\2', data)
        data = re.sub(r'(<dimen\s+name="mode_slider_mode_text_letter_spacing">).*?(</dimen>)', r'\g<1>0dp\2', data)
        dimens.write_text(data, encoding="utf-8")

def main():
    need(len(sys.argv) == 2, "Pemakaian: apply_snoopy_ui.py <folder-decode>")
    root = Path(sys.argv[1]).resolve()
    res = root / "res"
    if not res.is_dir():
        res = root / "resources" / "res"
    need(res.is_dir(), "Folder res APK hasil decode tidak ditemukan.")
    repo_root = Path(__file__).resolve().parent.parent
    patch_colors(res)
    write_assets(res, repo_root)
    patch_shutter(res / "layout" / "bottom_bar_layout.xml")
    patch_activity_main(res / "layout" / "activity_main.xml")
    patch_theme(res / "values" / "styles.xml")
    patch_fonts(res, root)
    print("Snoopy UI v2 diterapkan pada layer full-screen UI; preview camera.xml tetap bersih.")
    print("Semua kontrol kamera asli, listener, dan shutter progress overlay dipertahankan.")

if __name__ == "__main__":
    main()
