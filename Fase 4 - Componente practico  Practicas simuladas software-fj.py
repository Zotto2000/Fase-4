# UNAD ZCBOY
# CEAD: Sogamoso
# Curso: PROGRAMACIÓN - (213023A_2201)
# Fase 4 - Componente práctico - Prácticas simuladas - Rúbrica de evaluación y entrega de la actividad
# Estudiante: Jair Andres Rincon Guio
# Ejercicio Ejercicio 1: Sistema Integral de Gestión de Clientes, Servicios y Reservas 

import abc
import logging
import re
from datetime import datetime
from decimal import Decimal
import tkinter as tk
from tkinter import ttk


# LOGS


logging.basicConfig(
    filename="software_fj.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
    filemode="a"
)


# EXCEPCIONES


class SoftwareFJError(Exception):
    pass


class DatoInvalidoError(SoftwareFJError):
    pass


class ReservaError(SoftwareFJError):
    pass



# CLASE ABSTRACTA


class EntidadBase(abc.ABC):

    def __init__(self, id_entidad):

        if id_entidad <= 0:
            raise DatoInvalidoError(
                "El ID debe ser positivo."
            )

        self.id_entidad = id_entidad
        self.fecha_registro = datetime.now()

    @abc.abstractmethod
    def mostrar_info(self):
        pass



# CLIENTE


class Cliente(EntidadBase):

    def __init__(self, id_cliente, nombre, email):

        super().__init__(id_cliente)

        self.__nombre = ""
        self.__email = ""

        self.nombre = nombre
        self.email = email

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):

        if not isinstance(valor, str):
            raise DatoInvalidoError(
                "Nombre inválido."
            )

        valor = valor.strip()

        if len(valor) < 3:
            raise DatoInvalidoError(
                "Nombre demasiado corto."
            )

        self.__nombre = valor

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, valor):

        patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'

        if not re.match(patron, valor):
            raise DatoInvalidoError(
                "Correo inválido."
            )

        self.__email = valor.lower()

    def mostrar_info(self):
        return f"{self.nombre} - {self.email}"



# SERVICIO ABSTRACTO


class Servicio(abc.ABC):

    def __init__(self, nombre, tarifa_base):

        if tarifa_base <= 0:
            raise DatoInvalidoError(
                "Tarifa inválida."
            )

        self.nombre = nombre
        self.tarifa_base = Decimal(
            str(tarifa_base)
        )

    @abc.abstractmethod
    def calcular_costo(self, cantidad):
        pass

    @abc.abstractmethod
    def descripcion(self):
        pass



# SERVICIO SALA


class Sala(Servicio):

    def __init__(self):
        super().__init__(
            "Reserva Sala",
            100
        )

    def calcular_costo(self, horas):

        if horas <= 0:
            raise DatoInvalidoError(
                "Horas inválidas."
            )

        return (
            Decimal(str(horas))
            * self.tarifa_base
        )

    def descripcion(self):
        return "Servicio Sala"



# SERVICIO EQUIPO


class Equipo(Servicio):

    def __init__(self):
        super().__init__(
            "Alquiler Equipo",
            80
        )

    def calcular_costo(self, dias):

        if dias <= 0:
            raise DatoInvalidoError(
                "Días inválidos."
            )

        seguro = Decimal("25")

        return (
            Decimal(str(dias))
            * self.tarifa_base
            + seguro
        )

    def descripcion(self):
        return "Servicio Equipo"



# SERVICIO ASESORIA


class Asesoria(Servicio):

    def __init__(self):
        super().__init__(
            "Asesoria",
            150
        )

    # SOBRECARGA SIMULADA
    def calcular_costo(
            self,
            sesiones,
            descuento=0
    ):

        if sesiones <= 0:
            raise DatoInvalidoError(
                "Sesiones inválidas."
            )

        total = (
            Decimal(str(sesiones))
            * self.tarifa_base
        )

        total -= Decimal(str(descuento))

        return total

    def descripcion(self):
        return "Servicio Asesoria"



# RESERVA


class Reserva:

    def __init__(
            self,
            cliente,
            servicio,
            cantidad
    ):

        self.cliente = cliente
        self.servicio = servicio
        self.cantidad = cantidad
        self.estado = "PENDIENTE"

    def procesar(self):

        try:

            total = self.servicio.calcular_costo(
                self.cantidad
            )

            self.estado = "CONFIRMADA"

            mensaje = (
                f"Reserva Exitosa | "
                f"{self.cliente.nombre} | "
                f"{self.servicio.nombre} | "
                f"Total: ${total}"
            )

            logging.info(mensaje)

            return mensaje

        except Exception as e:

            self.estado = "ERROR"

            logging.error(str(e))

            return f"ERROR: {e}"

        finally:

            logging.info(
                f"Estado final: {self.estado}"
            )



# SISTEMA


class SistemaSoftwareFJ:

    def __init__(self):

        self.clientes = []
        self.reservas = []

    def buscar_cliente(self, id_cliente):

        for cliente in self.clientes:

            if cliente.id_entidad == id_cliente:
                return cliente

        return None

    def registrar_cliente(
            self,
            id_cliente,
            nombre,
            email
    ):

        if self.buscar_cliente(id_cliente):

            raise DatoInvalidoError(
                "Cliente ya registrado."
            )

        cliente = Cliente(
            id_cliente,
            nombre,
            email
        )

        self.clientes.append(cliente)

        return cliente

    def crear_servicio(self, tipo):

        if tipo == "Sala":
            return Sala()

        elif tipo == "Equipo":
            return Equipo()

        elif tipo == "Asesoria":
            return Asesoria()

        else:
            raise DatoInvalidoError(
                "Servicio inválido."
            )

    def crear_reserva(
            self,
            cliente,
            servicio,
            cantidad
    ):

        reserva = Reserva(
            cliente,
            servicio,
            cantidad
        )

        resultado = reserva.procesar()

        self.reservas.append(reserva)

        return resultado



# GUI


class Aplicacion:

    def __init__(self, root):

        self.sistema = SistemaSoftwareFJ()

        self.root = root
        self.root.title("SOFTWARE FJ")
        self.root.geometry("900x650")

        titulo = tk.Label(
            root,
            text="SISTEMA SOFTWARE FJ",
            font=("Arial", 18, "bold"),
            fg="blue"
        )

        titulo.pack(pady=10)

        frame = tk.Frame(root)
        frame.pack()

        tk.Label(frame, text="ID").grid(row=0, column=0)
        tk.Label(frame, text="Nombre").grid(row=1, column=0)
        tk.Label(frame, text="Email").grid(row=2, column=0)
        tk.Label(frame, text="Cantidad").grid(row=3, column=0)

        self.entry_id = tk.Entry(frame)
        self.entry_nombre = tk.Entry(frame)
        self.entry_email = tk.Entry(frame)
        self.entry_cantidad = tk.Entry(frame)

        self.entry_id.grid(row=0, column=1)
        self.entry_nombre.grid(row=1, column=1)
        self.entry_email.grid(row=2, column=1)
        self.entry_cantidad.grid(row=3, column=1)

        tk.Label(frame, text="Servicio").grid(row=4, column=0)

        self.combo = ttk.Combobox(
            frame,
            values=[
                "Sala",
                "Equipo",
                "Asesoria"
            ],
            state="readonly"
        )

        self.combo.grid(row=4, column=1)
        self.combo.current(0)

        boton = tk.Button(
            root,
            text="Procesar Reserva",
            bg="green",
            fg="white",
            command=self.procesar
        )

        boton.pack(pady=10)

        self.texto = tk.Text(
            root,
            width=100,
            height=25
        )

        self.texto.pack()

    def procesar(self):

        try:

            if not self.entry_id.get():
                raise DatoInvalidoError(
                    "Ingrese ID."
                )

            cantidad_texto = (
                self.entry_cantidad.get()
            )

            if not cantidad_texto:
                raise DatoInvalidoError(
                    "Ingrese cantidad."
                )

            cliente = (
                self.sistema.registrar_cliente(
                    int(self.entry_id.get()),
                    self.entry_nombre.get(),
                    self.entry_email.get()
                )
            )

            servicio = (
                self.sistema.crear_servicio(
                    self.combo.get()
                )
            )

            resultado = (
                self.sistema.crear_reserva(
                    cliente,
                    servicio,
                    int(cantidad_texto)
                )
            )

        except SoftwareFJError as e:

            resultado = f"ERROR CONTROLADO: {e}"

        except Exception as e:

            resultado = f"ERROR CRÍTICO: {e}"

        self.texto.insert(
            tk.END,
            resultado + "\n"
        )

        self.texto.see(tk.END)



# MAIN


if __name__ == "__main__":

    root = tk.Tk()

    app = Aplicacion(root)

    root.mainloop()