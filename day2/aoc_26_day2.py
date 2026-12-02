from pathlib import Path

ruta_txt = Path(__file__).with_name("input_day2.txt")
programa = ruta_txt.read_text(encoding="utf-8").strip()

colores = "roygbv"
actual = 0
distancia_total = 0

for instruccion in programa:
    destino = colores.index(instruccion)
    avance = (destino - actual) % 6

    if avance == 0:
        avance = 6

    distancia_total += avance
    actual = destino

print(distancia_total)

# Hay que reordenar el input para que se recorra la mayor cantidad posible,
# por ejemplo, al partir de r primero todas las r, luego las v, b y así sucesivamente

prioridad = "rvbgyo"
programa_reordenado = sorted(programa, key=prioridad.index)

actual = 0
distancia_total_reordenada = 0

for instruccion in programa_reordenado:
    destino = colores.index(instruccion)
    avance = (destino - actual) % 6

    if avance == 0:
        avance = 6

    distancia_total_reordenada += avance
    actual = destino

print(distancia_total_reordenada)