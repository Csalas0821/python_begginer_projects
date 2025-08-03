# 3er Intento Algoritmo de Dijkstra
import numpy as np
import heapq

# Creamos l amtriz
np.random.seed(45)
matriz = np.random.randint(1, 10, size=(30, 30))

def encontrar(src, trg):
    src = tuple(src)
    trg = tuple(trg)

    movimientos = [(1,0), (0,1), (-1,0),(0,-1)]
    filas, columnas = matriz.shape
    visitado = set()

    heap = [(matriz[src], src)]
    distancias = {src: matriz[src]}
    prev = {}

    while heap:
        costo_actual, posicion = heapq.heappop(heap)

        if posicion == trg:
            # Conseguimos el Camino
            path = []
            while posicion != src:
                path.append(posicion)
                posicion = prev[posicion]
            path.append(src)
            path.reverse()
            return path, costo_actual

        if posicion in visitado:
            continue

        visitado.add(posicion)

        for mov in movimientos:
            nueva_pos = (posicion[0] + mov[0], posicion[1] + mov[1])

            if 0 <= nueva_pos[0] < filas and 0 <= nueva_pos[1] < columnas:
                nuevo_costo = costo_actual + matriz[nueva_pos]

                if nueva_pos not in distancias or nuevo_costo < distancias[nueva_pos]:
                    distancias[nueva_pos] = nuevo_costo
                    prev[nueva_pos] = posicion
                    heapq.heappush(heap, (nuevo_costo, nueva_pos))

    return None, -1

camino, costo_total = encontrar([0,0], [5, 28])
print("Camino más corto: ", camino)
print("Costo total: ", costo_total)


