def fib_recursivo(n: int) -> int:
    """Calcula o n-ésimo termo da sequência de Fibonacci de forma recursiva."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n deve ser um número inteiro")
    if n < 0:
        raise ValueError("n deve ser maior ou igual a 0")

    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib_recursivo(n - 1) + fib_recursivo(n - 2)


def fib_linear(n: int) -> int:
    """Calcula o n-ésimo termo da sequência de Fibonacci de forma iterativa (O(n))."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n deve ser um número inteiro")
    if n < 0:
        raise ValueError("n deve ser maior ou igual a 0")

    if n == 0:
        return 0

    anterior, atual = 0, 1
    for _ in range(n - 1):
        anterior, atual = atual, anterior + atual
    return atual


inicio = int(input("Digite 1 para calcular Fibonacci de forma recursiva ou 2 para calcular de forma linear: "))

if inicio == 1:
    n = int(input("Digite o valor de n: "))
    print(f"fib_recursivo({n}) = {fib_recursivo(n)}")
elif inicio == 2:
    n = int(input("Digite o valor de n: "))
    print(f"fib_linear({n}) = {fib_linear(n)}")
else:
    print("Opção inválida!") 
    
