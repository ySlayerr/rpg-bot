karma = {}

def get_karma(user_id):
    return karma.get(user_id, 0)

def update_karma(user_id, media_dado, resultado_medio):
    if resultado_medio < media_dado:
        karma[user_id] = karma.get(user_id, 0) + 0.5
    else:
        karma[user_id] = karma.get(user_id, 0) - 0.5

    karma[user_id] = max(min(karma[user_id], 5), -5)
