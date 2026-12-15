def renew(loan):
    if loan["overdue"]:
        return 1, "denied overdue"
    return 0, f"renewed {loan['id']}"
