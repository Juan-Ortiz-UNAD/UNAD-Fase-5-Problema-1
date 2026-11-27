"""Universidad Nacional Abierta y a Distancia (UNAD)
Estudiante: Juan Felipe Ortiz Suarez
Curso: Fundamentos de programación
"""
# Formato por fila: [ID del Cliente, Duración (segundos), Número de clics]:
sesiones = [
    ["CLIENTE 1", 240, 12],  # Cumple >180 y >8 es "Alto"
    ["CLIENTE 2", 45, 5],    # Cumple <60 es "Bajo"
    ["CLIENTE 3", 120, 2],   # Cumple <3 es "Bajo"
    ["CLIENTE 4", 150, 6],   # No cumple Alto ni Bajo, es "Medio"
    ["CLIENTE 5", 180, 9],   # Duración es 180 (no >180), clics 9 es "Medio"
    ["CLIENTE 6", 310, 15],  # Cumple >180 y >8 es "Alto"
]


# 2. Función que calcula la clasificación de compromiso de una sesión:
def clasificar_compromiso(duracion: int | float, clics: int) -> str:
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# 3. Función que recorre la matriz y genera el informe:
def generar_informe(datos_sesiones: list) -> None:
    print("=== INFORME DE NIVEL DE COMPROMISO ===")
    for sesion in datos_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"Cliente: {id_cliente} | Compromiso: {clasificacion}")


# 4. Punto de entrada: ejecuta el programa al correr el archivo:
if __name__ == "__main__":
    generar_informe(sesiones)
