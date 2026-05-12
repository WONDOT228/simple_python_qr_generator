#!/usr/bin/env python3
"""
qr.py — генератор QR-кодов
Спрашивает ссылку и имя файла, сохраняет PNG и выводит QR в терминал.
"""

try:
    import qrcode
except ImportError:
    import subprocess, sys, os
    print("📦 Устанавливаю qrcode...")
    # Пробуем разные способы установки (macOS Homebrew, Linux, обычный pip)
    install_attempts = [
        [sys.executable, "-m", "pip", "install", "qrcode[pil]", "--break-system-packages", "-q"],
        [sys.executable, "-m", "pip", "install", "qrcode[pil]", "--user", "-q"],
        [sys.executable, "-m", "pip", "install", "qrcode[pil]", "-q"],
    ]
    installed = False
    for cmd in install_attempts:
        try:
            subprocess.check_call(cmd, stderr=subprocess.DEVNULL)
            installed = True
            break
        except subprocess.CalledProcessError:
            continue

    if not installed:
        print("\n❌ Не удалось установить автоматически.")
        print("👉 Установи вручную одной командой:\n")
        print("   pip install 'qrcode[pil]' --break-system-packages\n")
        print("   или через brew:\n")
        print("   brew install qrencode  # только для терминала")
        print("\n   или создай venv:")
        print("   python3 -m venv venv && source venv/bin/activate && pip install 'qrcode[pil]'")
        sys.exit(1)

    import qrcode

from pathlib import Path

# ── Цвета для терминала ──────────────────────────────────────────────
CYAN   = "\033[96m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
RESET  = "\033[0m"
BOLD   = "\033[1m"

def print_qr_terminal(url: str):
    """Рисует QR прямо в терминале символами █ и пробелами."""
    qr = qrcode.QRCode(border=1)
    qr.add_data(url)
    qr.make(fit=True)

    matrix = qr.get_matrix()
    print()
    for row in matrix:
        line = ""
        for cell in row:
            line += "██" if cell else "  "
        print(line)
    print()

def generate_png(url: str, filename: str):
    """Генерирует и сохраняет PNG-файл с QR-кодом."""
    if not filename.lower().endswith(".png"):
        filename += ".png"

    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)
    return Path(filename).resolve()

def main():
    print(f"\n{BOLD}{CYAN}╔══════════════════════════════╗")
    print(f"║      QR-код генератор  🔲    ║")
    print(f"╚══════════════════════════════╝{RESET}\n")

    # 1. Спрашиваем ссылку
    url = input(f"{YELLOW}🔗 Вставьте ссылку:{RESET} ").strip()
    if not url:
        print("❌ Ссылка не может быть пустой.")
        return

    # 2. Спрашиваем имя файла
    filename = input(f"{YELLOW}💾 Имя файла для сохранения{RESET} (Enter = qrcode.png): ").strip()
    if not filename:
        filename = "qrcode.png"

    # 3. QR в терминале
    print(f"\n{CYAN}QR-код для: {url}{RESET}")
    print_qr_terminal(url)

    # 4. Сохраняем PNG
    saved_path = generate_png(url, filename)
    print(f"{GREEN}{BOLD}✅ PNG сохранён: {saved_path}{RESET}\n")

if __name__ == "__main__":
    main()
