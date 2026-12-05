from pathlib import Path


def largo_minimo(codigo):
    for largo in range(1, len(codigo) + 1):
        colores_por_columna = {}
        compatible = True

        for posicion, color in enumerate(codigo):
            if color == "?":
                continue

            columna = posicion % largo

            if columna in colores_por_columna:
                if colores_por_columna[columna] != color:
                    compatible = False
                    break
            else:
                colores_por_columna[columna] = color

        if compatible:
            return largo

ruta_txt = Path(__file__).with_name("input_day4.txt")
total = 0

for linea in ruta_txt.read_text(encoding="utf-8").splitlines():
    codigo = linea.strip()

    if codigo:
        minimo = largo_minimo(codigo)
        total += minimo
        print(codigo, minimo)

print("Total:", total)

#SEGUNDA PARTE:

codigo_completo = ""
for linea in ruta_txt.read_text(encoding="utf-8").splitlines():
    codigo = linea.strip()
    if codigo:
        codigo_completo += codigo

minimo_total = largo_minimo(codigo_completo)
print("Largo mínimo del código completo:", minimo_total)