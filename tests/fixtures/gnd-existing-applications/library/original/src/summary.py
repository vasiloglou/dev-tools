def summary(loan):
    status = "reserved" if loan["reserved"] else "unreserved"
    return f"{loan['id']} {status}"
