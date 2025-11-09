#!/usr/bin/env python3
# -----------------------------------------
# Bappalang v2 — The funny desi programming language 😂
# Made by <Your Name>
# -----------------------------------------

import sys

def translate_bappalang(code: str) -> str:
    """Translate desi syntax into Python syntax"""
    replacements = {
        "agar ": "if ",
        "warna:": "else:",
        "jabtak ": "while ",
        "kaam ": "def ",
        "wapas ": "return ",
        "bol(": "print(",
        "bappa ": "",
        " ha": " True",
        " na": " False",
        "pooch(": "input(",
        "dabba ": "",
        "har ": "for ",
        " koshish:": " try:",
        " pakad ": " except ",
    }

    for k, v in replacements.items():
        code = code.replace(k, v)
    return code


def run_bappalang(code: str):
    """Execute Bappalang code safely"""
    lines = [ln.rstrip() for ln in code.splitlines() if ln.strip()]

    # Check structure
    if not (lines[0].strip() == "bolo" and lines[-1].strip() == "the end"):
        raise SyntaxError("🚫 Program must start with 'bolo' and end with 'the end'!")

    # Extract main body
    inner = "\n".join(lines[1:-1])
    translated = translate_bappalang(inner)

    env = {}
    safe_builtins = {
        'print': print,
        'range': range,
        'len': len,
        'int': int,
        'float': float,
        'str': str,
        'input': input,
        'True': True,
        'False': False,
        'list': list,
    }
    env.update(safe_builtins)

    try:
        exec(translated, env, env)
    except Exception as e:
        print("💥 Arre bhai! Kuch gadbad ho gaya 😅")
        print(f"👉 Error detail: {e}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python bappalang.py <filename.bappa>")
        return

    filename = sys.argv[1]
    if not filename.endswith(".bappa"):
        print("😅 File must have .bappa extension")
        return

    try:
        with open(filename, "r", encoding="utf-8") as f:
            code = f.read()
        run_bappalang(code)
    except FileNotFoundError:
        print("📂 File not found!")
    except Exception as e:
        print(f"💥 Some gadbad: {e}")


if __name__ == "__main__":
    main()
