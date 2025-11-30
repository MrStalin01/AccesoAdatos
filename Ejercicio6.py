"""Vas a desarrollar un pequeño sistema que gestione usuarios y registre sus actividades
dentro de una plataforma digital.
Debes implementar dos clases: User y Activity, trabajar con listas de objetos y emplear
validaciones con raise, además de usar filter, map o reduce en alguna parte del programa
principal.
1. Clase User
Cada objeto representará un usuario de la plataforma.
Debe contener atributos privados: username, email, age, active (booleano)
Validaciones obligatorias:
El nombre de usuario no puede estar vacío, ni contener espacios al inicio o final, y no puede ser numérico.
El email debe contener “@” y “.”; si no, lanza ValueError("Email inválido").
La edad debe ser un valor entero entre 14 y 120.
active será True por defecto.
Propiedades obligatorias:
email con setter validado.
age con setter validado.
Métodos obligatorios:
deactivate() que ponga
active a False.
activate() que ponga __active a True. __str__() que muestre: “Usuario: Ana (22 años) — Activo”
Clase Activity
Cada objeto representará una actividad realizada por un usuario dentro de la plataforma.
Atributos privados:__user (objeto User)__type (ej: "login","compra","comentario")__
duration (duración en minutos)
Validaciones:
user debe ser obligatoriamente un objeto de la clase User (si no, lanza
ValueError("Usuario inválido")).
El tipo debe ser uno de: "login","compra","comentario","visita".
La duración debe ser un número mayor que 0.
Propiedades:
duration con setter validado.
Método obligatorio:
__str__() que muestre la información así:-
“Actividad: login — Usuario: Ana — Duración: 5 min”
Debes:
a) Crear varios usuarios, algunos válidos y otros inválidos para comprobar que las
validaciones funcionan. Usa try/except y muestra los errores.
b) Guardar los usuarios válidos en una lista users.
c) Crear varias actividades, vinculadas a los usuarios creados. Asegúrate de probar
actividades inválidas (duraciones incorrectas, tipos no permitidos, usuario no válido, etc.)
d) Guardar las actividades válidas en una lista activities.
Herramientas obligatorias:
En algún punto del programa debes usar de forma obligatoria:
filter() para obtener todas las actividades de usuarios activos.
map() para obtener solo la duración de cada actividad (lista de enteros).
reduce() (de functools) para calcular el total de minutos registrados en actividades."""

from functools import *

class Hero:
    def __init__(self, name, race, power):
        try:
            self.__name = self.validatename(name)
            self.__race = self.validaterace(race)
            self.__power = self.validatepower(power)
            self.__inventory = []
            self.__available = True
        except ValueError as e:
            print(e)


    @staticmethod
    def validatename(name):
        if not name:
            raise ValueError("Nombre de héroe inválido")
        elif isinstance(name, int) or isinstance(name, float) or name.isnumeric():
            raise ValueError("Nombre de héroe inválido")
        elif len(name.strip()) < len(name):
            raise ValueError("Nombre de héroe inválido")
        return name

    @staticmethod
    def validaterace(race):
        if race != "humano" and race != "elfo" and race != "orco" and race != "enano":
            raise ValueError("La raza no es válida.")
        return race

    @staticmethod
    def validatepower(power):
        if power < 1 or power > 100:
            raise ValueError("El poder debe estar en el rango [1, 100]")
        return power

    def setpower(self, change):
        if self.__power + change < 1 or self.__power + change > 100:
            raise ValueError("El poder resultante debe star en el rango [1, 100]")
        self.__power = self.__power + change

    def setavailable(self, available):
        self.__available = available

    def additem(self, item):
        try:
            if not item:
                raise ValueError("El objeto no puede estar vacío")
            else:
                self.__inventory.append(item)
        except ValueError as e:
            print(e)


    def removeitem(self, item):
        try:
            if item in self.__inventory:
                del self.__inventory[self.__inventory.index(item)]
            else:
                raise ValueError("El objeto no está en el inventario")
        except ValueError as e:
            print(e)

    def getinventory(self):
        return self.__inventory

    def getavailable(self):
        return self.__available

    def getpower(self):
        return self.__power

    def getname(self):
        return self.__name

    def getrace(self):
        return self.__race

    def __str__(self):
        return f"Héroe: {self.__name} -- Raza: {self.__race} -- Poder: {self.__power} -- Objetos: {self.__inventory}"



heroes = []
try:
    Stalin = Hero("Stalin", "humano", 40)
    Juan = Hero("Juan", "orco", 80)
    Breo = Hero("Breo", "enano", 70)
    joven = Hero("Elfo Supremo", "elfo", 100)

    Stalin.additem("Lira")
    Stalin.additem("Armadura Ligera")
    Juan.additem("Maza")
    Juan.additem("Armadura Pesada")
    Juan.additem("Falda de Princesa")
    Juan.removeitem("Falda de Princesa")
    Breo.additem("Martillo Mágico")
    Breo.additem("Yunque")
except ValueError as e:
    print(e)

heroes.append(Stalin)
heroes.append(Juan)
heroes.append(Breo)
heroes.append(joven)

missions = [
    {
        "title": "Defender la Fortaleza",
        "difficulty": 40,
        "required_items": ["Maza"],
        "reward": 10
    },
    {
        "title": "Derrotar al Dragón Milenario",
        "difficulty": 50,
        "required_items": ["Espada Sagrada"],
        "reward": 15
    },
    {
        "title": "Entretener al Público",
        "difficulty": 20,
        "required_items": ["Lira"],
        "reward": 5
    }
]

def assign_mission(hero: Hero, mission):
    try:
        hasobjects = True
        if not hero.getavailable():
            raise ValueError(f"{hero.getname()} falló '{mission['title']}': El héroe no está disponible")
        for object in mission['required_items']:
            if object not in hero.getinventory():
                raise ValueError(f"{hero.getname()} falló '{mission['title']}': Faltan objetos requeridos")
        if hero.getpower() < mission['difficulty']:
            raise ValueError(f"{hero.getname()} falló '{mission['title']}': Poder insuficiente")
        hero.setpower(mission['reward'])
        hero.setavailable(False)
        print(f"{hero.getname()} completó la misión '{mission['title']}' y obtuvo +{mission['reward']} de poder.")
    except ValueError as e:
        print(e)

elite_elves = list(filter(lambda hero: hero.getrace() == "elfo" and hero.getpower() >= 60, heroes))
available_names = list(map(lambda hero: hero.getname() if hero.getavailable() == True else None, heroes))
podertotal = reduce(lambda cont, hero: hero.getpower() + cont, heroes, 0)

print("=== REGISTRO DE ELDORIA ===\n")
print("Héroes creados:")
for hero in heroes:
    print(f"- {hero}")
print("\n")

print("Intentando asignar misiones...")
assign_mission(Stalin, missions[2])
assign_mission(Breo, missions[1])
assign_mission(Stalin, missions[0])
assign_mission(Juan, missions[0])

print("\n")

print(f"Héroes élite:")
for elfo in elite_elves:
    print(f"- {elfo}")
print("\n")
print(f"Poder total de los héroes activos: {podertotal}")