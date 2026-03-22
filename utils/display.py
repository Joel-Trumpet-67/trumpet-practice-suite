import sys
from colorama import init, Fore, Style

init(autoreset=True)

if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf-8-sig"):
    import io 
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

BANNER = r"""
  _____                                _       ____              _ _
 |_   _|_ __ _   _ _ __ ___  _ __   ___| |_    / ___| _   _(_) |_ ___
   | | | '__| | | | '_ ` _ \| '_ \ / _ \ __|   \___ \| | | | | __/ _ \
   | | | |  | |_| | | | | | | |_) |  __/ |_     ___) | |_| | | ||  __/
   |_| |_|   \__,_|_| |_| |_| .__/ \___|\__|   |____/ \__,_|_|\__\___|
                              |_|
"""

def print_banner():
    width = 56
    print()
    print(Fore.CYAN + " +" + "-" * width + "+")
    print(Fore.CYAN + " |" + Fore.YELLOW + BANNER.center(width) + Fore.CYAN + "|")
    print(Fore.CYAN + " +" + "-" * width + "+")
    print()

def print_header(title):
    width = 56
    print()
    print(Fore.CYAN + " +" + "-" * width + "+")
    print(Fore.CYAN + " |" + Fore.YELLOW + title.center(width) + Fore.CYAN + "|")
    print(Fore.CYAN + " +" + "-" * width + "+")
    print()

def print_divider():
    print(Fore.WHITE + " +" + "-" * 56 + "+")

def print_menu_item(number, label):
    print(Fore.GREEN + f" [{number}] " + Fore.WHITE + label)

def print_success(msg):
    print(Fore.GREEN + " [OK] " + msg)

def print_error(msg):
    print(Fore.RED + " [!!] " + msg)

def print_info(msg):
    print(Fore.CYAN + " [i] " + msg)

def prompt(label):
    return input(Fore.YELLOW + f" >>{label}: " + Fore.WHITE)