def formatar_resultado_discord(data, entrada, hardcore=False):
    dados = data["resultados"]
    bonus = data["bonus"]
    total = data["total"]

    texto = f"`{entrada}` → {dados}"

    if bonus != 0:
        texto += f" + {bonus}"

    texto += f" = **{total}**"

    if data["criticos"] > 0:
        texto += f" 🔥{data['criticos']}"

    if data["falhas"] > 0:
        texto += f" 💀{data['falhas']}"

    if hardcore:
        texto += " ⚔️"

    return texto
