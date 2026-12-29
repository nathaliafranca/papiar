"""Acha erros mecânicos em um prompt. Uso: python lint.py prompt.txt"""
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path


def lint(text: str) -> list[tuple[int, str]]:
    found = []
    seen: list[tuple[int, str]] = []
    tags: list[tuple[str, int]] = []
    fence = None

    for n, line in enumerate(text.splitlines(), 1):
        if line.strip().startswith("```"):
            fence = None if fence else n
            continue
        if fence:
            continue

        body = line.strip()
        if re.search(r"\S {2,}\S", body) and not body.startswith("|"):
            found.append((n, "espaço duplo"))
        if not body.startswith("|") and (m := re.search(r"\b([^\W\d_]+)\s+\1\b", body, re.IGNORECASE)):
            found.append((n, f"palavra repetida: '{m.group(0)}'"))
        if re.search(r"\w +[,.;:!?](\s|$)", body):
            found.append((n, "espaço antes da pontuação"))
        if re.search(r",,|;;|(?<![./])\.\.(?![./])|[,;:]\.", body):
            found.append((n, "pontuação duplicada"))
        for a, b in ("()", "[]", "{}"):
            # "1)" no começo da linha é numeração, não parêntese sobrando
            clean = re.sub(r"^\w\)\s", "", body)
            if clean.count(a) != clean.count(b):
                found.append((n, f"'{a}{b}' sem par na linha"))

        for closing, name in re.findall(r"<(/?)([A-Za-z_][\w-]*)[^<>/]*>", body):
            if not closing:
                tags.append((name, n))
            elif any(t == name for t, _ in tags):
                while (top := tags.pop())[0] != name:
                    found.append((top[1], f"tag <{top[0]}> não fechada"))
            else:
                found.append((n, f"</{name}> fecha uma tag que não foi aberta"))

        norm = re.sub(r"\W+", " ", body.lower()).strip()
        if len(norm) >= 30 and not body.startswith("|"):
            for first, other in seen:
                if SequenceMatcher(None, norm, other).ratio() >= 0.9:
                    found.append((n, f"instrução repetida ou quase igual à linha {first}"))
                    break
            seen.append((n, norm))

    found += [(n, f"tag <{name}> não fechada") for name, n in tags]
    if fence:
        found.append((fence, "bloco de código não fechado"))
    return sorted(found)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    found = lint(Path(sys.argv[1]).read_text(encoding="utf-8"))
    for n, message in found:
        print(f"linha {n}: {message}")
    print(f"{len(found)} apontamento(s)")
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(main())
