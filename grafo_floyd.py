import sys

# Definimos un valor para representar el infinito (ausencia de conexión)
INF = float('inf')

def floyd_warshall(grafo):
    """
    Implementación del algoritmo Floyd-Warshall.
    Args:
        grafo: Matriz de adyacencia (NxN) donde grafo[i][j] es el peso de la arista.
               Usar INF si no hay conexión, y 0 si i == j.
    Returns:
        dist: Matriz D(n) con las distancias más cortas.
        pred: Matriz Pi con los predecesores para reconstruir caminos.
    """
    n = len(grafo)
    
    # 1. Inicialización
    # Creamos copias para no modificar el grafo original
    # dist[i][j] corresponderá a d(k) en la iteración
    dist = [[grafo[i][j] for j in range(n)] for i in range(n)]
    
    # Inicializar matriz de predecesores (Pi)
    # pred[i][j] es el vértice anterior a j en el camino desde i
    pred = [[None for _ in range(n)] for _ in range(n)]
    
    for i in range(n):
        for j in range(n):
            if i != j and dist[i][j] != INF:
                pred[i][j] = i  # El predecesor inicial es el nodo origen

    # 2. Bucle principal (Programación Dinámica)
    # k representa el vértice intermedio permitido {0, ..., k}
    for k in range(n):
        # i representa el vértice origen
        for i in range(n):
            # j representa el vértice destino
            for j in range(n):
                
                # Relación de recurrencia:
                # d_ij(k) = min( d_ij(k-1), d_ik(k-1) + d_kj(k-1) )
                if dist[i][j] > dist[i][k] + dist[k][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    
                    # Actualización de predecesores:
                    # Si pasamos por k, el predecesor de j es el mismo 
                    # que el predecesor de j viniendo desde k.
                    pred[i][j] = pred[k][j]

    # Detección de ciclos negativos (opcional pero recomendado)
    # Si la distancia de un nodo a sí mismo se vuelve negativa, hay un ciclo negativo.
    for i in range(n):
        if dist[i][i] < 0:
            print("Advertencia: Se detectó un ciclo de peso negativo.")
            
    return dist, pred

def reconstruir_camino(pred, u, v):
    """
    Reconstruye el camino desde u hasta v usando la matriz de predecesores.
    """
    if u == v:
        return [u]
    if pred[u][v] is None:
        return []  # No existe camino

    camino = [v]
    actual = v
    while actual != u:
        actual = pred[u][actual]
        camino.insert(0, actual) # Insertar al inicio
    return camino

# ==========================================
# EJEMPLO DE USO
# ==========================================

if __name__ == "__main__":
    # Representación del grafo (Matriz de Adyacencia W)
    # Ejemplo con 4 vértices (0, 1, 2, 3)
    # 0 -> 1 (peso 3)
    # 0 -> 2 (peso 8)
    # 1 -> 3 (peso 1)
    # 2 -> 1 (peso 4)
    # 3 -> 0 (peso 2)
    # 3 -> 2 (peso -5)  <-- Peso negativo (permitido en Floyd-Warshall)
    
    W = [
        [0,   3,   8, INF],
        [INF, 0, INF,   1],
        [INF, 4,   0, INF],
        [2, INF,  -5,   0]
    ]

    print("--- Calculando Floyd-Warshall ---")
    distancias, predecesores = floyd_warshall(W)

    print("\nMatriz de Distancias D(n):")
    for fila in distancias:
        print(fila)

    print("\nMatriz de Predecesores Pi:")
    for fila in predecesores:
        print(fila)

    # Ejemplo de reconstrucción de camino
    inicio, fin = 0, 2
    camino = reconstruir_camino(predecesores, inicio, fin)
    
    print(f"\nCamino más corto de {inicio} a {fin}: {camino}")
    print(f"Costo total: {distancias[inicio][fin]}")