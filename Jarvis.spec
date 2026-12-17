# -*- mode: python ; coding: utf-8 -*-
"""PyInstaller spec: builds dist/Jarvis.exe (one file, no console window)."""

from PyInstaller.utils.hooks import collect_all, collect_data_files

ort_datas, ort_binaries, ort_hidden = collect_all("onnxruntime")
oww_datas = collect_data_files("openwakeword")
try:
    # On Windows the PortAudio DLL lives in the top-level _sounddevice_data folder.
    sd_datas = collect_data_files("_sounddevice_data")
except Exception:
    sd_datas = []

datas = list(ort_datas) + list(oww_datas) + list(sd_datas) + [("assets/jarvis.ico", "assets")]
binaries = list(ort_binaries)
hiddenimports = list(ort_hidden) + [
    "jarvis",
    "jarvis.selfcheck",
    "jarvis.ui.main_window",
    "jarvis.ui.self_check_dialog",
    "jarvis.ui.settings_dialog",
    "jarvis.ui.orb",
    "jarvis.ui.theme",
    "openwakeword",
    "openwakeword.model",
    "openwakeword.utils",
    "sounddevice",
    "pyautogui",
    "pyperclip",
    "mss",
    "PIL",
    "httpx",
]

excludes = [
    "PySide6.QtWebEngineCore",
    "PySide6.QtWebEngineWidgets",
    "PySide6.QtWebEngineQuick",
    "PySide6.QtWebChannel",
    "PySide6.QtQuick",
    "PySide6.QtQuick3D",
    "PySide6.QtQml",
    "PySide6.QtPdf",
    "PySide6.QtPdfWidgets",
    "PySide6.Qt3DCore",
    "PySide6.Qt3DRender",
    "PySide6.QtMultimedia",
    "PySide6.QtSql",
    "PySide6.QtDesigner",
    "PySide6.QtTest",
    "tkinter",
    "pytest",
    "matplotlib",
]

a = Analysis(
    ["jarvis/__main__.py"],
    pathex=["."],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=excludes,
    noarchive=False,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="Jarvis",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon="assets/jarvis.ico",
)
