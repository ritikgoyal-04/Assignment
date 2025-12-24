from memory.memory_store import get_memory

def plan():
    mem = get_memory()

    if "आय" not in mem:
        return "ASK_INCOME"
    if "उम्र" not in mem:
        return "ASK_AGE"

    return "CHECK_ELIGIBILITY"