n = 10

def fun(total, i, n):
    if i > n:
        return total
    return fun(total + i, i + 1, n)

result = fun(0, 1, n)
print(result)

