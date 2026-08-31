from __future__ import annotations

import argparse
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

from app.config import APP_VERSION

NAME = "DiscordWebhookSender"
DIST = os.path.join(ROOT, "release")
WORK = os.path.join(ROOT, "build")

EXCLUDES = ("matplotlib", "scipy", "pandas", "IPython", "notebook", "pytest",
            "tkinter", "cv2", "torch", "PyQt5", "PyQt6",
            "PySide6.QtWebEngineCore", "PySide6.Qt3DCore", "PySide6.QtCharts",
            "PySide6.QtQuick", "PySide6.QtQml", "PySide6.QtMultimedia")


def build(onefile: bool, clean: bool) -> int:
    args = [
        sys.executable, "-m", "PyInstaller",
        "--noconfirm",
        "--windowed",
        "--name", NAME,
        "--distpath", DIST,
        "--workpath", WORK,
        "--specpath", WORK,
        "--add-data", f"{os.path.join(ROOT, 'assets')}{os.pathsep}assets",
        "--onefile" if onefile else "--onedir",
    ]
    if clean:
        args.append("--clean")
    for module in EXCLUDES:
        args += ["--exclude-module", module]
    args.append(os.path.join(ROOT, "main.py"))

    print(f"Собираю {NAME} {APP_VERSION}", "(один файл)" if onefile else "(папка)")
    print("Занимает пару минут: PyInstaller упаковывает Qt.\n")

    started = time.time()
    result = subprocess.run(args, cwd=ROOT)
    if result.returncode != 0:
        print("\nСборка не удалась.")
        return result.returncode

    target = os.path.join(DIST, NAME + (".exe" if onefile else ""))
    size = os.path.getsize(target) if os.path.isfile(target) else sum(
        os.path.getsize(os.path.join(r, f))
        for r, _d, fs in os.walk(target) for f in fs)

    print(f"\nГотово за {time.time() - started:.0f} с")
    print(f"Результат: {target}")
    print(f"Размер: {size / 1024 / 1024:.0f} МБ")
    print("\nПапки data рядом с exe нет — программа создаст её при первом запуске.")
    return 0


def main():
    p = argparse.ArgumentParser(description="Сборка Discord Webhook Sender в exe")
    p.add_argument("--onedir", action="store_true",
                   help="собрать папкой вместо одного файла: стартует быстрее")
    p.add_argument("--clean", action="store_true",
                   help="очистить кеш PyInstaller перед сборкой")
    args = p.parse_args()

    os.makedirs(DIST, exist_ok=True)
    return build(not args.onedir, args.clean)


if __name__ == "__main__":
    sys.exit(main())
