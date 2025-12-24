memory = {}

def update_memory(key, value):
    old_value = memory.get(key)
    memory[key] = value
    return old_value

def get_memory():
    return memory