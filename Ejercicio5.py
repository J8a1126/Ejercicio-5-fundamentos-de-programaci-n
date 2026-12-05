# Constante para clasificar la jornada laboral
UMBRAL_SOBRETIEMPO = 40

# Matriz de horas trabajadas
# Nombre, Lunes, Martes, Miércoles, Jueves, Viernes

RECURSOS = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 8, 9, 8, 9],
    ["Marta", 7, 8, 7, 8, 8],
    ["Carlos", 10, 9, 8, 9, 8]
]


# Función para validar las horas trabajadas
def validar_horas(horas):
    if len(horas) != 5:
        return False

    for hora in horas:
        if not isinstance(hora, (int, float)) or hora < 0:
            return False

    return True


# Función para calcular y clasificar la jornada laboral
def calcular_jornada(horas):
    total = sum(horas)

    if total > UMBRAL_SOBRETIEMPO:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


# Procedimiento para generar el informe
def generar_informe(recursos):
    total_equipo = 0
    sobretiempo = 0
    horario_estandar = 0
    registros_invalidos = 0

    print("=" * 65)
    print("          INFORME DE HORAS SEMANALES")
    print("=" * 65)

    print(f"{'Nombre':<15}{'Total horas':<18}{'Clasificación'}")
    print("-" * 65)

    # Recorrer la matriz de recursos
    for recurso in recursos:
        nombre = recurso[0]
        horas = recurso[1:]

        if validar_horas(horas):
            total, clasificacion = calcular_jornada(horas)

            total_equipo += total

            if total > UMBRAL_SOBRETIEMPO:
                sobretiempo += 1
            else:
                horario_estandar += 1

            print(f"{nombre:<15}{total:<18}{clasificacion}")

        else:
            registros_invalidos += 1
            print(f"{nombre}: Error en las horas registradas.")

    # Presentar el resumen general
    print("=" * 65)
    print("RESUMEN GENERAL")
    print("-" * 65)

    print(f"Total de recursos registrados: {len(recursos)}")
    print(f"Total de horas del equipo: {total_equipo}")
    print(f"Recursos con horario estándar: {horario_estandar}")
    print(f"Recursos con sobretiempo: {sobretiempo}")
    print(f"Registros inválidos: {registros_invalidos}")

    print("=" * 65)


# Función principal
def main():
    generar_informe(RECURSOS)


# Ejecución del programa
if __name__ == "__main__":
    main()
