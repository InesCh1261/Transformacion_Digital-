def calcular_promedio(numeros: list[float]) -> float:
    """Calcula el promedio aritmético de una lista de números.

    Args:
        numeros (list[float]): Lista de valores numéricos (enteros o flotantes).

    Returns:
        float: El promedio de los números ingresados. Retorna 0.0 si la lista está vacía.
    """
    if not numeros:
        return 0.0
    
    return sum(numeros) / len(numeros)


notas = [8.5, 9.0, 10.0, 7.5]
resultado = calcular_promedio(notas)
print(f"El promedio es: {resultado}")
