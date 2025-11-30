"""Diseña una clase Participant que gestione los datos de una persona inscrita a un evento
educativo.
La clase tendrá atributos privados para el nombre, el email y un estado booleano que indica
si ha pagado la inscripción.
En el constructor, valida que el nombre no esté vacío y que el email contenga el
carácter “@”. Si alguno no cumple, lanza ValueError.
Implementa propiedades para permitir modificar el email con las mismas
validaciones.
Agrega los métodos pay() para marcar al participante como pagado, y cancel() para
revertirlo.
El método __str__
debe mostrar el nombre, email y si el participante ha completado
el pago."""


class Participant:
    def __init__(self, nombre, email):
        if not nombre:
            raise ValueError("El nombre no puede estar vacío.")
        if "@" not in email:
            raise ValueError("El email debe contener el carácter '@'.")

        self._nombre = nombre
        self._email = email
        self.pay = False 

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, nuevo_email):
        if "@" not in nuevo_email:
            raise ValueError("El nuevo email debe contener el carácter '@'.")
        self._email = nuevo_email

    def pay(self):
        self.pay = True

    def cancel(self):
        self.pay = False

    def __str__(self):
        estado_pago = "Pago Completado ✅" if self.pay else "Pendiente ❌"
        return f"Participante: {self._nombre}\nEmail: {self._email}\nEstado de Pago: {estado_pago}"


print("--- Creación de Participante ---")
try:
    p1 = Participant("Ana López", "ana.lopez@ejemplo.com")
    print(p1)

    print("\n--- Modificación de Email ---")
    p1.email = "anita.lopez@nuevo.org"
    print(f"Email actualizado: {p1.email}")

    print("\n--- Marcar Pago ---")
    p1.pay()
    print(p1)

    print("\n--- Cancelar Pago ---")
    p1.cancel()
    print(p1)

    print("\n--- Intentar Email Inválido ---")
    p1.email = "invalido.com" 

except ValueError as e:
    print(f"Error de Validación: {e}")