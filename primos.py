def _validar(n: int) -> None:
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n deve ser um número inteiro")
    if n <= 1:
        raise ValueError("n deve ser maior que 1")


def _eh_primo(numero: int, divisor: int = 2) -> bool:
    """Testa primalidade recursivamente, tentando divisores até raiz(numero)."""
    if divisor * divisor > numero:
        return True
    if numero % divisor == 0:
        return False
    return _eh_primo(numero, divisor + 1)


def primos_recursivo(n: int, atual: int = 2) -> list[int]:
    """Retorna os primos até n, construindo a lista recursivamente."""
    _validar(n)
    if atual > n:
        return []
    if _eh_primo(atual):
        return [atual] + primos_recursivo(n, atual + 1)
    return primos_recursivo(n, atual + 1)


def primos_linear(n: int) -> list[int]:
    """Retorna os primos até n usando crivo linear (O(n))."""
    _validar(n)

    eh_composto = [False] * (n + 1)
    primos: list[int] = []

    for i in range(2, n + 1):
        if not eh_composto[i]:
            primos.append(i)
        for p in primos:
            if i * p > n:
                break
            eh_composto[i * p] = True
            if i % p == 0:
                break

    return primos


inicio = int(input("Digite 1 para calcular os primos de forma recursiva ou 2 para calcular de forma linear: "))

if inicio == 1:
    n = int(input("Digite o valor de n: "))
    print(f"primos_recursivo({n}) = {primos_recursivo(n)}")
elif inicio == 2:
    n = int(input("Digite o valor de n: "))
    print(f"primos_linear({n}) = {primos_linear(n)}")
else:
    print("Opção inválida!")