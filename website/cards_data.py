"""Card numbers counted from the game's own data (src/data/cards.ts), so the website's counts
("510 cards", "16 categories", per-category numbers) always match the game."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))

def load_cards():
    s = open(os.path.join(HERE, '..', 'src', 'data', 'cards.ts'), encoding='utf-8').read()
    raw = s[s.index('const RAW'):s.index('export const CARDS')]
    out = {}
    for m in re.finditer(r'\n  (\w+): \[(.*?)\n  \],', raw, re.S):
        out[m.group(1)] = [(a, b, int(c)) for a, b, c in re.findall(r"\['([^']*)',\s*'([^']*)',\s*(\d)\]", m.group(2))]
    return out

COUNTS = {cid: len(cards) for cid, cards in load_cards().items()}
TOTAL = sum(COUNTS.values())
N_CATS = len(COUNTS)

def ar(n):
    """Arabic-Indic digits for Arabic text."""
    return str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))
