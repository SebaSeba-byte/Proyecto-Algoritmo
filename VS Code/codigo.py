# ==========================================
# SISTEMA DE CONTROL DE DOSIFICACION
# DE MEDICAMENTOS
# ==========================================

pacientes = []


# ==========================================
# CALCULO DE DOSIS
# ==========================================

def calcular_dosis(peso, medicamento):

    medicamento = medicamento.lower()

    if medicamento == "metformina":
        return peso * 10

    elif medicamento == "insulina rapida":
        return peso * 0.5

    elif medicamento == "insulina humana nph":
        return peso * 0.4

    elif medicamento == "sitagliptina":
        return peso * 1

    elif medicamento == "glibenclamida":
        return peso * 0.2

    else:
        return 0


# ==========================================
# REGISTRAR PACIENTE
# ==========================================

def registrar_paciente():

    print("\nREGISTRO DE PACIENTE")

    paciente = {}

    paciente["id"] = input("ID Paciente: ")
    paciente["nombre"] = input("Nombre: ")

    paciente["edad"] = int(input("Edad: "))
    paciente["peso"] = float(input("Peso (kg): "))

    paciente["tipo_diabetes"] = input(
        "Tipo Diabetes (Tipo1/Tipo2/Gestacional): "
    )

    paciente["semanas_gestacion"] = int(
        input("Semanas de gestación (0 si no aplica): ")
    )

    paciente["glucosa"] = float(
        input("Nivel de glucosa (mg/dL): ")
    )

    paciente["medicamento"] = input("Medicamento: ")

    dosis = calcular_dosis(
        paciente["peso"],
        paciente["medicamento"]
    )

    paciente["dosis"] = round(dosis, 2)

    if dosis > 1000:
        paciente["estado"] = "SOBREDOSIS"

    elif dosis < 100:
        paciente["estado"] = "SUBDOSIFICACION"

    else:
        paciente["estado"] = "DOSIS SEGURA"

    pacientes.append(paciente)

    print("\nPaciente registrado correctamente")
    print("Dosis calculada:", paciente["dosis"])
    print("Estado:", paciente["estado"])


# ==========================================
# MOSTRAR PACIENTES
# ==========================================

def mostrar_pacientes():

    if len(pacientes) == 0:
        print("\nNo existen registros")
        return

    print("\nLISTA DE PACIENTES")

    for p in pacientes:

        print("-" * 50)

        print("ID:", p["id"])
        print("Nombre:", p["nombre"])
        print("Edad:", p["edad"])
        print("Peso:", p["peso"])
        print("Tipo Diabetes:", p["tipo_diabetes"])
        print("Glucosa:", p["glucosa"])
        print("Medicamento:", p["medicamento"])
        print("Dosis:", p["dosis"])
        print("Estado:", p["estado"])


# ==========================================
# BUSQUEDA SECUENCIAL
# ==========================================

def busqueda_secuencial():

    nombre = input("\nIngrese nombre a buscar: ")

    encontrado = False

    for paciente in pacientes:

        if paciente["nombre"].lower() == nombre.lower():

            print("\nPaciente encontrado")
            print(paciente)

            encontrado = True

    if not encontrado:
        print("Paciente no encontrado")


# ==========================================
# BUSQUEDA BINARIA
# ==========================================

def busqueda_binaria():

    if len(pacientes) == 0:
        print("No hay pacientes")
        return

    lista = sorted(
        pacientes,
        key=lambda x: x["nombre"].lower()
    )

    nombre = input(
        "\nNombre a buscar (binaria): "
    ).lower()

    inicio = 0
    fin = len(lista) - 1

    while inicio <= fin:

        medio = (inicio + fin) // 2

        valor = lista[medio]["nombre"].lower()

        if valor == nombre:

            print("\nPaciente encontrado")
            print(lista[medio])

            return

        elif nombre < valor:

            fin = medio - 1

        else:

            inicio = medio + 1

    print("Paciente no encontrado")


# ==========================================
# ORDENAMIENTO BURBUJA
# DOSIS
# ==========================================

def ordenar_burbuja():

    n = len(pacientes)

    for i in range(n):

        for j in range(0, n - i - 1):

            if pacientes[j]["dosis"] > pacientes[j + 1]["dosis"]:

                pacientes[j], pacientes[j + 1] = (
                    pacientes[j + 1],
                    pacientes[j]
                )

    print("\nPacientes ordenados por dosis")
    mostrar_pacientes()


# ==========================================
# ORDENAMIENTO SELECCION
# EDAD
# ==========================================

def ordenar_seleccion():

    n = len(pacientes)

    for i in range(n):

        minimo = i

        for j in range(i + 1, n):

            if pacientes[j]["edad"] < pacientes[minimo]["edad"]:

                minimo = j

        pacientes[i], pacientes[minimo] = (
            pacientes[minimo],
            pacientes[i]
        )

    print("\nPacientes ordenados por edad")
    mostrar_pacientes()


# ==========================================
# ORDENAMIENTO INSERCION
# PESO
# ==========================================

def ordenar_insercion():

    for i in range(1, len(pacientes)):

        actual = pacientes[i]

        j = i - 1

        while j >= 0 and \
              pacientes[j]["peso"] > actual["peso"]:

            pacientes[j + 1] = pacientes[j]

            j -= 1

        pacientes[j + 1] = actual

    print("\nPacientes ordenados por peso")
    mostrar_pacientes()


# ==========================================
# REPORTE GENERAL
# ==========================================

def reporte_general():

    if len(pacientes) == 0:

        print("\nNo existen pacientes")

        return

    total = len(pacientes)

    promedio_edad = sum(
        p["edad"] for p in pacientes
    ) / total

    promedio_peso = sum(
        p["peso"] for p in pacientes
    ) / total

    promedio_glucosa = sum(
        p["glucosa"] for p in pacientes
    ) / total

    promedio_dosis = sum(
        p["dosis"] for p in pacientes
    ) / total

    print("\n=========== REPORTE ===========")

    print("Total Pacientes:", total)

    print(
        "Edad Promedio:",
        round(promedio_edad, 2)
    )

    print(
        "Peso Promedio:",
        round(promedio_peso, 2)
    )

    print(
        "Glucosa Promedio:",
        round(promedio_glucosa, 2)
    )

    print(
        "Dosis Promedio:",
        round(promedio_dosis, 2)
    )


# ==========================================
# MENU PRINCIPAL
# ==========================================

while True:

    print("\n")
    print("=" * 50)
    print("SISTEMA DE CONTROL DE DOSIFICACION")
    print("=" * 50)

    print("1. Registrar paciente")
    print("2. Mostrar pacientes")
    print("3. Busqueda secuencial")
    print("4. Busqueda binaria")
    print("5. Ordenamiento burbuja")
    print("6. Ordenamiento seleccion")
    print("7. Ordenamiento insercion")
    print("8. Reporte general")
    print("9. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        registrar_paciente()

    elif opcion == "2":
        mostrar_pacientes()

    elif opcion == "3":
        busqueda_secuencial()

    elif opcion == "4":
        busqueda_binaria()

    elif opcion == "5":
        ordenar_burbuja()

    elif opcion == "6":
        ordenar_seleccion()

    elif opcion == "7":
        ordenar_insercion()

    elif opcion == "8":
        reporte_general()

    elif opcion == "9":

        print("\nGracias por utilizar el sistema")
        break

    else:

        print("Opcion invalida")# ==========================================
# SISTEMA DE CONTROL DE DOSIFICACION
# DE MEDICAMENTOS
# ==========================================

pacientes = []


# ==========================================
# CALCULO DE DOSIS
# ==========================================

def calcular_dosis(peso, medicamento):

    medicamento = medicamento.lower()

    if medicamento == "metformina":
        return peso * 10

    elif medicamento == "insulina rapida":
        return peso * 0.5

    elif medicamento == "insulina humana nph":
        return peso * 0.4

    elif medicamento == "sitagliptina":
        return peso * 1

    elif medicamento == "glibenclamida":
        return peso * 0.2

    else:
        return 0


# ==========================================
# REGISTRAR PACIENTE
# ==========================================

def registrar_paciente():

    print("\nREGISTRO DE PACIENTE")

    paciente = {}

    paciente["id"] = input("ID Paciente: ")
    paciente["nombre"] = input("Nombre: ")

    paciente["edad"] = int(input("Edad: "))
    paciente["peso"] = float(input("Peso (kg): "))

    paciente["tipo_diabetes"] = input(
        "Tipo Diabetes (Tipo1/Tipo2/Gestacional): "
    )

    paciente["semanas_gestacion"] = int(
        input("Semanas de gestación (0 si no aplica): ")
    )

    paciente["glucosa"] = float(
        input("Nivel de glucosa (mg/dL): ")
    )

    paciente["medicamento"] = input("Medicamento: ")

    dosis = calcular_dosis(
        paciente["peso"],
        paciente["medicamento"]
    )

    paciente["dosis"] = round(dosis, 2)

    if dosis > 1000:
        paciente["estado"] = "SOBREDOSIS"

    elif dosis < 100:
        paciente["estado"] = "SUBDOSIFICACION"

    else:
        paciente["estado"] = "DOSIS SEGURA"

    pacientes.append(paciente)

    print("\nPaciente registrado correctamente")
    print("Dosis calculada:", paciente["dosis"])
    print("Estado:", paciente["estado"])


# ==========================================
# MOSTRAR PACIENTES
# ==========================================

def mostrar_pacientes():

    if len(pacientes) == 0:
        print("\nNo existen registros")
        return

    print("\nLISTA DE PACIENTES")

    for p in pacientes:

        print("-" * 50)

        print("ID:", p["id"])
        print("Nombre:", p["nombre"])
        print("Edad:", p["edad"])
        print("Peso:", p["peso"])
        print("Tipo Diabetes:", p["tipo_diabetes"])
        print("Glucosa:", p["glucosa"])
        print("Medicamento:", p["medicamento"])
        print("Dosis:", p["dosis"])
        print("Estado:", p["estado"])


# ==========================================
# BUSQUEDA SECUENCIAL
# ==========================================

def busqueda_secuencial():

    nombre = input("\nIngrese nombre a buscar: ")

    encontrado = False

    for paciente in pacientes:

        if paciente["nombre"].lower() == nombre.lower():

            print("\nPaciente encontrado")
            print(paciente)

            encontrado = True

    if not encontrado:
        print("Paciente no encontrado")


# ==========================================
# BUSQUEDA BINARIA
# ==========================================

def busqueda_binaria():

    if len(pacientes) == 0:
        print("No hay pacientes")
        return

    lista = sorted(
        pacientes,
        key=lambda x: x["nombre"].lower()
    )

    nombre = input(
        "\nNombre a buscar (binaria): "
    ).lower()

    inicio = 0
    fin = len(lista) - 1

    while inicio <= fin:

        medio = (inicio + fin) // 2

        valor = lista[medio]["nombre"].lower()

        if valor == nombre:

            print("\nPaciente encontrado")
            print(lista[medio])

            return

        elif nombre < valor:

            fin = medio - 1

        else:

            inicio = medio + 1

    print("Paciente no encontrado")


# ==========================================
# ORDENAMIENTO BURBUJA
# DOSIS
# ==========================================

def ordenar_burbuja():

    n = len(pacientes)

    for i in range(n):

        for j in range(0, n - i - 1):

            if pacientes[j]["dosis"] > pacientes[j + 1]["dosis"]:

                pacientes[j], pacientes[j + 1] = (
                    pacientes[j + 1],
                    pacientes[j]
                )

    print("\nPacientes ordenados por dosis")
    mostrar_pacientes()


# ==========================================
# ORDENAMIENTO SELECCION
# EDAD
# ==========================================

def ordenar_seleccion():

    n = len(pacientes)

    for i in range(n):

        minimo = i

        for j in range(i + 1, n):

            if pacientes[j]["edad"] < pacientes[minimo]["edad"]:

                minimo = j

        pacientes[i], pacientes[minimo] = (
            pacientes[minimo],
            pacientes[i]
        )

    print("\nPacientes ordenados por edad")
    mostrar_pacientes()


# ==========================================
# ORDENAMIENTO INSERCION
# PESO
# ==========================================

def ordenar_insercion():

    for i in range(1, len(pacientes)):

        actual = pacientes[i]

        j = i - 1

        while j >= 0 and \
              pacientes[j]["peso"] > actual["peso"]:

            pacientes[j + 1] = pacientes[j]

            j -= 1

        pacientes[j + 1] = actual

    print("\nPacientes ordenados por peso")
    mostrar_pacientes()


# ==========================================
# REPORTE GENERAL
# ==========================================

def reporte_general():

    if len(pacientes) == 0:

        print("\nNo existen pacientes")

        return

    total = len(pacientes)

    promedio_edad = sum(
        p["edad"] for p in pacientes
    ) / total

    promedio_peso = sum(
        p["peso"] for p in pacientes
    ) / total

    promedio_glucosa = sum(
        p["glucosa"] for p in pacientes
    ) / total

    promedio_dosis = sum(
        p["dosis"] for p in pacientes
    ) / total

    print("\n=========== REPORTE ===========")

    print("Total Pacientes:", total)

    print(
        "Edad Promedio:",
        round(promedio_edad, 2)
    )

    print(
        "Peso Promedio:",
        round(promedio_peso, 2)
    )

    print(
        "Glucosa Promedio:",
        round(promedio_glucosa, 2)
    )

    print(
        "Dosis Promedio:",
        round(promedio_dosis, 2)
    )


# ==========================================
# MENU PRINCIPAL
# ==========================================

while True:

    print("\n")
    print("=" * 50)
    print("SISTEMA DE CONTROL DE DOSIFICACION")
    print("=" * 50)

    print("1. Registrar paciente")
    print("2. Mostrar pacientes")
    print("3. Busqueda secuencial")
    print("4. Busqueda binaria")
    print("5. Ordenamiento burbuja")
    print("6. Ordenamiento seleccion")
    print("7. Ordenamiento insercion")
    print("8. Reporte general")
    print("9. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        registrar_paciente()

    elif opcion == "2":
        mostrar_pacientes()

    elif opcion == "3":
        busqueda_secuencial()

    elif opcion == "4":
        busqueda_binaria()

    elif opcion == "5":
        ordenar_burbuja()

    elif opcion == "6":
        ordenar_seleccion()

    elif opcion == "7":
        ordenar_insercion()

    elif opcion == "8":
        reporte_general()

    elif opcion == "9":

        print("\nGracias por utilizar el sistema")
        break

    else:

        print("Opcion invalida")