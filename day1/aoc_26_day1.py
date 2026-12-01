from pathlib import Path

ruta_txt = Path(__file__).with_name("input_day1.txt")
conteos = {}

with ruta_txt.open() as archivo:
    for linea in archivo.read().splitlines():
        if linea.isdigit():
            id_num = int(linea)
            conteos[id_num] = conteos.get(id_num, 0) + 1

#print(conteos)

for descendente in (True, False):
    ids = sorted(conteos, key=conteos.get, reverse=descendente)[:3]

    producto = 1
    for id_num in ids:
        producto *= id_num

    print(ids)
    print(producto)