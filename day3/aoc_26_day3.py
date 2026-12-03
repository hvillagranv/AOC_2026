from pathlib import Path

ruta_txt = Path(__file__).with_name("input_day3.txt")



matriz = [list(linea) for linea in ruta_txt.read_text(encoding="utf-8").strip().split("\n")]

filas = len(matriz)
columnas = len(matriz[0])
contador = 0
for i in range(filas):
    for j in range(columnas):
        if matriz[i][j] == "#":
            for k in range(i + 1, filas):
                for l in range(j + 1, columnas):
                    if k - i == l - j and matriz[i][l] == "#" and matriz[k][j] == "#" and matriz[k][l] == "#":
                        contador += 1

print(contador)

contador = 0

for i in range(filas):
    for j in range(columnas):
        if matriz[i][j] == "#":
            for k in range(i, filas):
                # En la misma fila, empieza a la derecha de (i, j).
                inicio_l = j + 1 if k == i else 0

                for l in range(inicio_l, columnas):
                    if matriz[k][l] != "#":
                        continue

                    diferencia_fila = k - i
                    diferencia_columna = l - j

                    for giro_fila, giro_columna in (
                        (-diferencia_columna, diferencia_fila),
                        (diferencia_columna, -diferencia_fila),
                    ):
                        fila_3 = i + giro_fila
                        columna_3 = j + giro_columna
                        fila_4 = k + giro_fila
                        columna_4 = l + giro_columna

                        if (
                            0 <= fila_3 < filas
                            and 0 <= columna_3 < columnas
                            and 0 <= fila_4 < filas
                            and 0 <= columna_4 < columnas
                            and matriz[fila_3][columna_3] == "#"
                            and matriz[fila_4][columna_4] == "#"
                        ):
                            contador += 1

print(contador // 4)




