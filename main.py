def decimal_to_binary(n):
    if n == 0: return "0"
    res = ""
    while n > 0:
        res = str(n % 2) + res
        n //= 2
    return res

print(decimal_to_binary(12))