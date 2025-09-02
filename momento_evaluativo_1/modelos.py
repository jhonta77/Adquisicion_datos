from __future__ import annotations
from datetime import date, datetime
from enum import Enum
from abc import ABC


class EstadoCita(Enum):
    PENDIENTE = "Pendiente"
    ATENDIDA = "Atendida"
    CANCELADA = "Cancelada"


class Servicio:
    """Representa un servicio ofrecido por el salón de belleza."""
    def __init__(self, codigo: str, descripcion: str, valor: float, duracion_min: int) -> None:
        self.__codigo = codigo
        self.__descripcion = descripcion
        self.__valor = float(valor)
        self.__duracion_min = int(duracion_min)

    @property
    def codigo(self) -> str:
        """Obtiene el código único del servicio."""
        return self.__codigo

    @property
    def descripcion(self) -> str:
        """Obtiene la descripción del servicio."""
        return self.__descripcion

    @property
    def valor(self) -> float:
        """Obtiene el valor monetario del servicio."""
        return self.__valor

    @valor.setter
    def valor(self, v: float) -> None:
        """Establece el valor monetario del servicio, con validación."""
        if v < 0:
            raise ValueError("El valor del servicio no puede ser negativo.")
        self.__valor = float(v)

    @property
    def duracion_min(self) -> int:
        """Obtiene la duración en minutos del servicio."""
        return self.__duracion_min

    def __repr__(self) -> str:
        return f"Servicio(codigo={self.__codigo!r}, desc={self.__descripcion!r}, valor={self.__valor}, dur={self.__duracion_min})"


class Usuario(ABC):
    """Clase base abstracta para todos los usuarios del sistema."""
    def __init__(self, cedula: str, nombres: str, apellidos: str, telefono: str, fecha_nacimiento: date | str) -> None:
        self._cedula = cedula              # protegido
        self._nombres = nombres            # protegido
        self._apellidos = apellidos        # protegido
        self._telefono = telefono          # protegido
        if isinstance(fecha_nacimiento, str):
            # Permite 'YYYY-MM-DD'
            self._fecha_nacimiento = date.fromisoformat(fecha_nacimiento)
        else:
            self._fecha_nacimiento = fecha_nacimiento

    @property
    def cedula(self) -> str:
        """Obtiene la cédula del usuario."""
        return self._cedula

    @property
    def nombres(self) -> str:
        """Obtiene los nombres del usuario."""
        return self._nombres

    @property
    def apellidos(self) -> str:
        """Obtiene los apellidos del usuario."""
        return self._apellidos

    @property
    def telefono(self) -> str:
        """Obtiene el teléfono del usuario."""
        return self._telefono

    @telefono.setter
    def telefono(self, t: str) -> None:
        """Establece el teléfono del usuario."""
        self._telefono = t

    # Igualdad por cédula (útil para comparar referencias de usuarios)
    def __eq__(self, other: object) -> bool:
        return isinstance(other, Usuario) and self._cedula == other._cedula

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(cedula={self._cedula!r}, nombres={self._nombres!r}, apellidos={self._apellidos!r})"


class Administrador(Usuario):
    """Usuario con permisos para administrar el sistema (crear servicios, asignar citas)."""
    def crear_servicio(self, codigo: str, descripcion: str, valor: float, duracion_min: int) -> Servicio:
        """Crea una nueva instancia de Servicio."""
        return Servicio(codigo, descripcion, valor, duracion_min)

    def asignar_cita(self, cliente: Usuario, servicio: Servicio, empleado: Empleado, fecha_hora: datetime) -> Cita:
        """
        Crea y asigna una nueva cita, validando las reglas de negocio.
        - El empleado debe ser apto para el servicio.
        - Un empleado no puede atenderse a sí mismo.
        """
        # Validar aptitud del empleado para el servicio
        if empleado.servicio_asignado is None or empleado.servicio_asignado.codigo != servicio.codigo:
            raise ValueError("Empleado no apto para realizar el servicio indicado.")

        # Regla: si el cliente es Empleado, debe ser distinto al empleado asignado
        if isinstance(cliente, Empleado) and cliente == empleado:
            raise ValueError("Un empleado no puede autoatenderse. Debe ser atendido por OTRO empleado.")

        return Cita(cliente, servicio, empleado, fecha_hora)


class Empleado(Usuario):
    """Usuario que trabaja en el salón y presta servicios."""
    def __init__(self, cedula: str, nombres: str, apellidos: str, telefono: str, fecha_nacimiento: date | str, servicio_asignado: Servicio | None) -> None:
        super().__init__(cedula, nombres, apellidos, telefono, fecha_nacimiento)
        self._servicio_asignado = servicio_asignado  # puede asignarse luego

    @property
    def servicio_asignado(self) -> Servicio | None:
        """Obtiene el servicio de especialidad del empleado."""
        return self._servicio_asignado

    @servicio_asignado.setter
    def servicio_asignado(self, servicio: Servicio) -> None:
        """Asigna un servicio de especialidad al empleado."""
        self._servicio_asignado = servicio


class Cliente(Usuario):
    """Usuario que recibe los servicios del salón."""
    pass


class Cita:
    """Representa una cita agendada en el sistema."""
    def __init__(self, cliente: Usuario, servicio: Servicio, empleado: Empleado, fecha_hora: datetime) -> None:
        self._cliente = cliente
        self._servicio = servicio
        self._empleado = empleado
        self._fecha_hora = fecha_hora
        self._estado = EstadoCita.PENDIENTE
        self._valor_pagar = self._calcular_valor()

    # --- Reglas de negocio ---
    def _calcular_valor(self) -> float:
        base = self._servicio.valor
        # 50% si cliente es Admin
        if isinstance(self._cliente, Administrador):
            return round(base * 0.5, 2)
        # 30% si cliente es Empleado (y ya se validó que es distinto del empleado asignado)
        if isinstance(self._cliente, Empleado):
            return round(base * 0.7, 2)
        # 100% en otro caso
        return round(base, 2)

    def cancelar(self, usuario: Usuario) -> bool:
        if self._estado != EstadoCita.PENDIENTE:
            return False
        if usuario == self._cliente or isinstance(usuario, Administrador):
            self._estado = EstadoCita.CANCELADA
            return True
        return False

    def marcar_atendida(self) -> None:
        if self._estado == EstadoCita.PENDIENTE:
            self._estado = EstadoCita.ATENDIDA

    # --- Getters de lectura ---
    @property
    def estado(self) -> EstadoCita:
        return self._estado

    @property
    def valor_pagar(self) -> float:
        return self._valor_pagar

    @property
    def cliente(self) -> Usuario:
        return self._cliente

    @property
    def empleado(self) -> Empleado:
        return self._empleado

    @property
    def servicio(self) -> Servicio:
        return self._servicio

    @property
    def fecha_hora(self) -> datetime:
        return self._fecha_hora

    def __repr__(self) -> str:  
        return f"Cita(cliente={self._cliente!r}, servicio={self._servicio.descripcion!r}, empleado={self._empleado!r}, fecha_hora={self._fecha_hora}, estado={self._estado.value!r}, valor={self._valor_pagar})"
