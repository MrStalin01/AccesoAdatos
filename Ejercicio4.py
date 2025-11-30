"""Diseña una clase Employee que tenga los atributos privados nombre, horas trabajadas y
precio por hora.
El constructor debe validar:
El nombre no puede ser numérico ni estar vacío.
Las horas deben ser un valor entero entre 1 y 200.
El precio por hora debe ser mayor que 5.
Si algo no es válido, lanza ValueError.
Implementa una propiedad para modificar las horas con validación.
El “__str__” mostrará el nombre y lo que ha ganado ese mes.
En el programa principal:
Crea varios empleados.
Usa map() para transformar la lista de empleados en una lista con sus salarios
finales del mes.
Muestra los resultados.
Gestiona los errores con try/except si algún empleado no es válido."""

class Employee:
    def __init__(self, nombre, horas_trabajadas, precio_por_hora):
        self._validate_nombre(nombre)
        self._validate_horas(horas_trabajadas)
        self._validate_precio(precio_por_hora)

        self._nombre = nombre
        self._horas_trabajadas = horas_trabajadas
        self._precio_por_hora = precio_por_hora

    def _validate_nombre(self, nombre):
        if not nombre:
            raise ValueError("El nombre no puede estar vacío.")
        if str(nombre).strip().isdigit():
            raise ValueError("El nombre no puede ser numérico.")

    def _validate_horas(self, horas):
        if not isinstance(horas, int) or not (1 <= horas <= 200):
            raise ValueError("Las horas deben ser un valor entero entre 1 y 200.")

    def _validate_precio(self, precio):
        try:
            precio_float = float(precio)
        except (TypeError, ValueError):
            raise ValueError("El precio por hora debe ser un número.")

        if precio_float <= 5:
            raise ValueError("El precio por hora debe ser mayor que 5.")
        self._precio_por_hora = precio_float

    @property
    def horas_trabajadas(self):
        return self._horas_trabajadas

    @horas_trabajadas.setter
    def horas_trabajadas(self, nuevas_horas):
        self._validate_horas(nuevas_horas)
        self._horas_trabajadas = nuevas_horas

    def calcular_salario(self):
        return self._horas_trabajadas * self._precio_por_hora

    def __str__(self):
        salario = self.calcular_salario()
        return f"{self._nombre}: ha ganado €{salario:.2f} este mes."


empleados = []
datos_empleados = [
    ("Carlos Ruiz", 160, 15.50),
    ("María Gómez", 180, 20),
    ("Paco Sanz", 50, 6.0),
    ("Luis", 250, 10.0),
    ("45", 100, 12.0)
]

print("--- Creando Empleados ---")
for nombre, horas, precio in datos_empleados:
    try:
        empleado = Employee(nombre, horas, precio)
        empleados.append(empleado)
        print(f"✅ Empleado '{nombre}' creado correctamente.")
    except ValueError as e:
        print(f"❌ ERROR al crear empleado '{nombre}': {e}")

def obtener_salario_final(empleado):
    return empleado.calcular_salario()

salarios_finales = list(map(obtener_salario_final, empleados))

print("\n--- 💰 Salarios Finales del Mes (Usando map()) ---")

print(f"Lista de Salarios: {salarios_finales}")

print("\n--- 📋 Reporte Completo de Salarios ---")
for empleado in empleados:
    print(empleado)