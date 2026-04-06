modos = {}

def set_modo(guild_id, valor):
    modos[guild_id] = valor

def get_modo(guild_id):
    return modos.get(guild_id, False)  # False = normal, True = hardcore
