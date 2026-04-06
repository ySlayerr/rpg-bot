import random
from karma import get_karma, update_karma

def rolar_dados(quantidade, lados, bonus, user_id, hardcore=False):
    resultados = []
    criticos = 0
    falhas = 0

    karma = get_karma(user_id)

    for _ in range(quantidade):
        roll = random.randint(1, lados)

        # só aplica karma se NÃO for hardcore
        if not hardcore:
            ajuste = int(karma // 2)
            roll = max(1, min(lados, roll + ajuste))

        resultados.append(roll)

        if roll == lados:
            criticos += 1
        elif roll == 1:
            falhas += 1

    soma = sum(resultados)
    total = soma + bonus

    media_dado = (lados + 1) / 2
    resultado_medio = soma / quantidade

    if not hardcore:
        update_karma(user_id, media_dado, resultado_medio)

    return {
        "resultados": resultados,
        "soma": soma,
        "bonus": bonus,
        "total": total,
        "criticos": criticos,
        "falhas": falhas,
        "karma": karma
    }
