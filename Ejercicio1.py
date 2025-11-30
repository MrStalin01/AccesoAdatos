class Pet:
    def __init__(self, nombre, especie, edad):
        if not nombre or not isinstance(nombre, str):
            raise ValueError("El nombre no puede estar vacío y debe ser una cadena de texto.")
        if not especie or not isinstance(especie, str):
            raise ValueError("La especie no puede estar vacía y debe ser una cadena de texto.")
        if not isinstance(edad, int) or edad <= 0:
            raise ValueError("La edad debe ser un número entero mayor que 0.")

        self._nombre = nombre
        self._especie = especie
        self._edad = edad

    def vacunar(self, respuesta):
        respuesta = respuesta.lower().strip()
        if respuesta == "s":
            print(f"{self._nombre} ha sido marcado como Vacunado.")
            return True
        elif respuesta == "n":
            print(f"{self._nombre} ha sido marcado como NO Vacunado.")
            return False
        else:
            raise ValueError("La respuesta debe ser 's' (sí) o 'n' (no).")

    def __str__(self):
        return f"Nombre: {self._nombre}, Especie: {self._especie}, Edad: {self._edad}"


continuar = True

while continuar:
    try:
        nombre = input("\nIntroduce el nombre de tu mascota: ")
        especie = input("Introduce la especie: ")

        try:
            edad = int(input("Introduce la edad de tu mascota: "))
        except ValueError:
            print("⚠️ Error: La edad introducida no es un número. Inténtalo de nuevo.")
            continue

        mi_mascota = Pet(nombre, especie, edad)

        respuesta_vacuna = input(f"¿Está {mi_mascota._nombre} vacunado (s/n)? ")
        estado_vacuna_externo = mi_mascota.vacunar(respuesta_vacuna)

        estado_texto = "Sí" if estado_vacuna_externo else "No"

        print("\n--- Registro de Mascota ---")
        print(str(mi_mascota))
        print(f"Vacunado: {estado_texto}")
        print("--------------------------")

        usuario = input("¿Deseas introducir otra mascota (s/n)? ").lower()

        if usuario == "s":
            continuar = True
        elif usuario == "n":
            continuar = False
        else:
            print("Entrada inválida. Saliendo del programa por seguridad.")
            continuar = False

    except ValueError as e:
        print(f"\n❌ Error de Validación: {e}")
        print("Vuelve a intentarlo.\n")
        continuar = True