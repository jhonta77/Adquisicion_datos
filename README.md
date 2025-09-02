# Sistema de Gestión de Citas para Salón de Belleza

Este es un sistema de línea de comandos (CLI) para gestionar las citas de un salón de belleza. Permite crear usuarios (administradores, empleados y clientes), servicios y citas, aplicando reglas de negocio como descuentos y validación de horarios.

## Características

*   **Gestión de Usuarios:** Creación y administración de diferentes tipos de usuarios (Administradores, Empleados, Clientes).
*   **Gestión de Servicios:** Creación de los servicios que ofrece el salón de belleza.
*   **Gestión de Citas:** Creación, asignación y cancelación de citas.
*   **Reglas de Negocio:**
    *   Cálculo de descuentos automáticos para clientes que son empleados (30%) o administradores (50%).
    *   Validación para que un empleado no pueda atenderse a sí mismo.
    *   Asignación de citas solo a empleados aptos para el servicio solicitado.

## Estructura del Proyecto

```
Adquisicion_datos/
├── momento_evaluativo_1/
│   ├── Diagrama_momento_evaluativo_1.webp
│   ├── main_interactivo.py
│   └── modelos.py
└── README.md
```

*   **`modelos.py`**: Contiene todas las clases que modelan el dominio del problema (usuarios, servicios, citas).
*   **`main_interactivo.py`**: Es el punto de entrada de la aplicación. Contiene la lógica para interactuar con el usuario y gestionar las citas.
*   **`Diagrama_momento_evaluativo_1.webp`**: Diagrama de clases del sistema.

## Diagrama de Clases (Representación Textual)

```
+-----------------+           +-----------------+
|     Usuario     |<>---------|      Cita       |
+-----------------+           +-----------------+
| - _cedula       |           | - _cliente      |
| - _nombres      |           | - _servicio     |
| - _apellidos    |           | - _empleado     |
| - _telefono     |           | - _fecha_hora   |
| - _fecha_nac    |           | - _estado       |
+-----------------+           | - _valor_pagar  |
        ^                     +-----------------+
        |                             ^
        |                             |
+-----------------+           +-----------------+
|  Administrador  |           |     Servicio    |
+-----------------+           +-----------------+
|                 |           | - _codigo       |
+-----------------+           | - _descripcion  |
        ^                     | - _valor        |
        |                     | - _duracion_min |
+-----------------+           +-----------------+
|     Empleado    |
+-----------------+
| - _servicio_asig|
+-----------------+
        ^
        |
+-----------------+
|      Cliente    |
+-----------------+
```

## Clases y Métodos

### `modelos.py`

#### `EstadoCita(Enum)`

Enumerado que representa los estados de una cita.

*   `PENDIENTE`
*   `ATENDIDA`
*   `CANCELADA`

#### `Servicio`

Representa un servicio ofrecido por el salón.

*   `__init__(self, codigo, descripcion, valor, duracion_min)`
*   `codigo`: `str` - Código único del servicio.
*   `descripcion`: `str` - Descripción del servicio.
*   `valor`: `float` - Precio del servicio.
*   `duracion_min`: `int` - Duración en minutos del servicio.

#### `Usuario(ABC)`

Clase base abstracta para todos los usuarios.

*   `__init__(self, cedula, nombres, apellidos, telefono, fecha_nacimiento)`
*   `cedula`: `str` - Cédula del usuario.
*   `nombres`: `str` - Nombres del usuario.
*   `apellidos`: `str` - Apellidos del usuario.
*   `telefono`: `str` - Teléfono del usuario.
*   `fecha_nacimiento`: `date` - Fecha de nacimiento del usuario.

#### `Administrador(Usuario)`

Usuario con permisos para administrar el sistema.

*   `crear_servicio(self, codigo, descripcion, valor, duracion_min)`: Crea un nuevo servicio.
*   `asignar_cita(self, cliente, servicio, empleado, fecha_hora)`: Crea y asigna una nueva cita.

#### `Empleado(Usuario)`

Usuario que trabaja en el salón y presta servicios.

*   `servicio_asignado`: `Servicio` - El servicio que el empleado está capacitado para realizar.

#### `Cliente(Usuario)`

Usuario que recibe los servicios del salón.

#### `Cita`

Representa una cita agendada.

*   `__init__(self, cliente, servicio, empleado, fecha_hora)`
*   `_calcular_valor()`: Calcula el valor a pagar aplicando descuentos si el cliente es `Administrador` o `Empleado`.
*   `cancelar(self, usuario)`: Cambia el estado de la cita a `CANCELADA`.
*   `marcar_atendida()`: Cambia el estado de la cita a `ATENDIDA`.

### `main_interactivo.py`

#### `main()`

Función principal que orquesta el flujo de la aplicación.

1.  **Selección de Cliente:** Pide al usuario que elija si el cliente es nuevo, un empleado existente o un administrador existente.
2.  **Selección de Servicio:** Muestra los servicios disponibles y pide al usuario que elija uno.
3.  **Selección de Empleado:** Muestra los empleados aptos para el servicio seleccionado y pide al usuario que elija uno.
4.  **Ingreso de Fecha y Hora:** Pide al usuario que ingrese la fecha y hora de la cita.
5.  **Creación de la Cita:** Crea la cita con los datos proporcionados.
6.  **Acciones Opcionales:** Permite al usuario cancelar la cita o marcarla como atendida.

## Cómo Ejecutar el Proyecto

1.  Asegúrate de tener Python 3 instalado.
2.  Navega al directorio `momento_evaluativo_1`.
3.  Ejecuta el siguiente comando en tu terminal:

```bash
python main_interactivo.py
```

El programa te guiará a través de los pasos para crear una nueva cita.
