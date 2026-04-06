import re

def parse_input(entrada):
    pattern = r'(\d*)d(\d+)([+-]\d+)?'
    match = re.fullmatch(pattern, entrada.replace(" ", ""))

    if not match:
        return None

    quantidade = int(match.group(1)) if match.group(1) else 1
    lados = int(match.group(2))
    bonus = int(match.group(3)) if match.group(3) else 0

    return quantidade, lados, bonus
