


def powDaC(x,n):
    if n == 0:
        result = 1
    else:
        if n == 1:
            result = x
        else:
            if n % 2 == 0:
                aux = powDaC(x, n // 2)
                result = aux * aux
            else:
                result = x * powDaC(x, n - 1)
    return result


#powDaC
print('Cálculo de x ** n por D y V')
x = float(input('valor de x: '))
n = int(input('valor de n: '))
print('x ** n', powDaC(x, n))