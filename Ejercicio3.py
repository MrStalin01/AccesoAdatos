"""Crea una clase Movie que represente una película guardada en una lista de favoritos. La
clase tendrá los atributos privados título, género y puntuación.
El constructor debe validar:
El título no puede estar vacío.
El género debe ser uno de: "acción","comedia","drama","terror".
La puntuación debe ser un número flotante entre 0 y 10.
Si alguien introduce datos incorrectos, lanza el ValueError correspondiente.
Implementa propiedades para poder modificar los atributos con las mismas
validaciones y “__str__” para mostrar la película en una línea.
En el programa principal, crea una lista de varias películas y utiliza filter() para obtener solo
las que tengan una puntuación igual o superior a 7, mostrando el resultado.
Captura todas las excepciones que se generen al crear películas inválidas."""


class Movie:
    GENEROS_VALIDOS = ["acción", "comedia", "drama", "terror"]

    def __init__(self, titulo, genero, puntuacion):
        self.titulo = titulo
        self.genero = genero
        self.puntuacion = puntuacion

    @property
    def titulo(self):
        return self._titulo

    @titulo.setter
    def titulo(self, nuevo_titulo):
        if not nuevo_titulo.strip():
            raise ValueError("El título no puede estar vacío.")
        self._titulo = nuevo_titulo.strip()

    @property
    def genero(self):
        return self._genero

    @genero.setter
    def genero(self, nuevo_genero):
        genero_limpio = nuevo_genero.lower().strip()
        if genero_limpio not in self.GENEROS_VALIDOS:
            raise ValueError(f"El género debe ser uno de: {', '.join(self.GENEROS_VALIDOS)}")
        self._genero = genero_limpio

    @property
    def puntuacion(self):
        return self._puntuacion

    @puntuacion.setter
    def puntuacion(self, nueva_puntuacion):
        try:
            puntuacion_float = float(nueva_puntuacion)
        except (TypeError, ValueError):
            raise ValueError("La puntuación debe ser un número.")

        if not (0 <= puntuacion_float <= 10):
            raise ValueError("La puntuación debe ser un número flotante entre 0 y 10.")

        self._puntuacion = puntuacion_float

    # --- Método __str__ ---
    def __str__(self):
        return f"{self._titulo} ({self._genero.capitalize()}) - Puntuación: {self._puntuacion:.1f}"


print("--- Lista Completa de Películas ---")
try:
    favoritas = [
        Movie("Interestelar", "acción", 8.9),
        Movie("La La Land", "drama", 7.8),
        Movie("Scary Movie", "comedia", 4.5),
        Movie("El Exorcista", "terror", 7.9),
        Movie("El Club de la Pelea", "drama", 9.2),
        Movie("Deadpool", "comedia", 6.8)
    ]

    for peli in favoritas:
        print(peli)

except ValueError as e:
    print(f"\n❌ Error al crear una película: {e}")
    favoritas = []

def es_pelicula_top(pelicula):
    return pelicula.puntuacion >= 7.0

peliculas_top = list(filter(es_pelicula_top, favoritas))

print("\n--- 🌟 Películas con Puntuación 7.0 o Superior ---")
if peliculas_top:
    for peli in peliculas_top:
        print(peli)
else:
    print("No se encontraron películas con puntuación alta.")

print("\n--- Demostración de Validación de Propiedad ---")
try:
    p1 = favoritas[0]
    p1.puntuacion = 9.5
    print(f"Puntuación de '{p1.titulo}' modificada a {p1.puntuacion}")
    p1.genero = "ciencia ficción"

except IndexError:
    print("No se pudo demostrar la modificación: la lista de películas está vacía.")
except ValueError as e:
    print(f"Error al modificar el atributo: {e}")