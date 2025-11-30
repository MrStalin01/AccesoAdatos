"""Crea una clase Food que represente un producto alimenticio con atributos privados nombre,
calorías y cantidad (en gramos).
Validaciones: El nombre debe ser texto no vacío.
Las calorías deben ser un número positivo.
La cantidad debe ser un valor entero entre 10 y 500.
Implementa propiedades para modificar la cantidad y las calorías con validación y
“__str__” para mostrar la información del alimento.
En el programa principal, crea una lista de alimentos y usa reduce() (de functools) para
calcular: El total de calorías consumidas sumando (calorías * cantidad / 100) de cada alimento.
Gestiona todas las excepciones necesarias (por ejemplo si algún alimento no es válido)."""

from functools import *


class Food:
    def __init__(self, nombre, calorias, cantidad):
        self._validate_nombre(nombre)
        self._validate_calorias(calorias)
        self._validate_cantidad(cantidad)

        self._nombre = nombre
        self._calorias = calorias
        self._cantidad = cantidad

    def _validate_nombre(self, nombre):
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre debe ser texto no vacío.")

    def _validate_calorias(self, calorias):
        try:
            calorias_float = float(calorias)
        except (TypeError, ValueError):
            raise ValueError("Las calorías deben ser un número positivo.")

        if calorias_float <= 0:
            raise ValueError("Las calorías deben ser un número positivo.")
        self._calorias = calorias_float

    def _validate_cantidad(self, cantidad):
        if not isinstance(cantidad, int) or not (10 <= cantidad <= 500):
            raise ValueError("La cantidad debe ser un valor entero entre 10 y 500 gramos.")
        self._cantidad = cantidad

    @property
    def calorias(self):
        return self._calorias

    @calorias.setter
    def calorias(self, nuevas_calorias):
        self._validate_calorias(nuevas_calorias)
        self._calorias = nuevas_calorias

    @property
    def cantidad(self):
        return self._cantidad

    @cantidad.setter
    def cantidad(self, nueva_cantidad):
        self._validate_cantidad(nueva_cantidad)
        self._cantidad = nueva_cantidad

    def calcular_calorias_totales(self):
        return (self._calorias * self._cantidad) / 100

    def __str__(self):
        calorias_por_porcion = self.calcular_calorias_totales()
        return f"{self._nombre} ({self._cantidad}g) - {self._calorias:.1f} kcal/100g. Total: {calorias_por_porcion:.1f} kcal"

alimentos = []
datos_alimentos = [
    ("Manzana", 52, 150),
    ("Arroz Blanco", 130, 250),
    ("Salmón", 208, 120),
    ("Zumo", 45, 600),
    ("", 100, 100)
]

print("--- Creando Alimentos ---")
for nombre, calorias, cantidad in datos_alimentos:
    try:
        alimento = Food(nombre, calorias, cantidad)
        alimentos.append(alimento)
        print(f"✅ Alimento '{alimento._nombre}' añadido: {alimento}")
    except ValueError as e:
        print(f"❌ ERROR al crear alimento '{nombre}': {e}")

def sumar_calorias(total_acumulado, alimento):
    return total_acumulado + alimento.calcular_calorias_totales()

total_calorias_consumidas = 0
if alimentos:
    total_calorias_consumidas = reduce(sumar_calorias, alimentos, 0)

print("\n--- 📊 Cálculo Total de Calorías ---")
print(f"Total de alimentos válidos procesados: {len(alimentos)}")
print(f"Total de calorías consumidas: {total_calorias_consumidas:.2f} kcal")