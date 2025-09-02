
# $$$
# ME1 Estructuras de Datos - Salón de Belleza (INTERACTIVO)
# Archivo: main_interactivo.py
# Este archivo es INTERACTIVO para práctica personal.
# Para la ENTREGA, se recomienda un main.py con datos creados en código,
# sin input() (yo te lo puedo generar aparte).
# $$$

from datetime import datetime
from momento_evaluativo_1.modelos import Servicio, Administrador, Empleado, Cliente, EstadoCita

# ------------------ Semilla de datos (hardcodeado) ------------------
# Dos administradores (cumplir "al menos dos objetos" de la clase)
admin1 = Administrador("1001", "Laura", "Gomez", "3111111111", "1990-05-01")
admin2 = Administrador("1002", "Carlos", "Vega", "3000000000", "1988-03-10")

# Servicios creados por admin1
serv_corte    = admin1.crear_servicio("S1", "Corte",    20000, 30)
serv_pedicure = admin1.crear_servicio("S2", "Pedicure", 35000, 50)
serv_masaje   = admin1.crear_servicio("S3", "Masaje",   50000, 60)

SERVICIOS = [serv_corte, serv_pedicure, serv_masaje]

# Empleados con su especialidad (≥ 2 objetos)
emp_corte    = Empleado("2001", "Pedro", "Lopez", "3222222222", "1995-04-03", serv_corte)
emp_pedicure = Empleado("2002", "Ana",   "Mora",  "3001234567", "1997-12-10", serv_pedicure)
emp_masaje   = Empleado("2003", "Luis",  "Rios",  "3105555555", "1992-06-21", serv_masaje)

EMPLEADOS = [emp_corte, emp_pedicure, emp_masaje]
ADMINS    = [admin1, admin2]

# Cliente de ejemplo extra (cumplir "al menos dos objetos" de Cliente)
cliente_demo = Cliente("3000", "Demo", "Cliente", "3110000000", "2001-01-01")


# ------------------ Utilidades CLI ------------------
def elegir_opcion(msg: str, opciones_validas: list[str]) -> str:
    while True:
        val = input(msg).strip().lower()
        if val in opciones_validas:
            return val
        print(f"Opción inválida. Respuestas válidas: {', '.join(opciones_validas)}")

def elegir_de_lista(items, etiqueta):
    # Muestra enumerado 1..N y retorna el elemento elegido
    if not items:
        raise ValueError("La lista está vacía.")
    for i, it in enumerate(items, start=1):
        print(f"{i}. {etiqueta(it)}")
    while True:
        s = input(f"Elige (1-{len(items)}): ").strip()
        if s.isdigit():
            idx = int(s)
            if 1 <= idx <= len(items):
                return items[idx-1]
        print("Selección inválida. Intenta de nuevo.")

def parsear_fecha_hora(msg: str) -> datetime:
    # Acepta "YYYY-MM-DD HH:MM" o "YYYY-MM-DDTHH:MM"
    while True:
        s = input(msg).strip()
        for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M"):
            try:
                return datetime.strptime(s, fmt)
            except ValueError:
                pass
        print("Formato inválido. Usa 'YYYY-MM-DD HH:MM' (ej: 2025-09-02 10:00)")


# ------------------ Flujo Interactivo ------------------
def main():
    print("="*60)
    print("  🧴  Sistema de Citas - Salón de Belleza (INTERACTIVO)")
    print("="*60)

    # 1) Tipo de cliente
    print("\n¿Quién será el CLIENTE de la cita?")
    print("   - 'cliente'     → crear un cliente nuevo ingresando datos")
    print("   - 'empleado'    → elegir un empleado existente como cliente (aplica 30%)")
    print("   - 'administrador' → elegir un admin existente como cliente (aplica 50%)")
    tipo = elegir_opcion("Escribe cliente/empleado/administrador: ", ["cliente", "empleado", "administrador"])

    if tipo == "cliente":
        # Datos del cliente nuevos
        print("\nIngresa datos del cliente:")
        cedula = input("Cédula: ").strip()
        nombres = input("Nombres: ").strip()
        apellidos = input("Apellidos: ").strip()
        telefono = input("Teléfono: ").strip()
        fecha_nac = input("Fecha nacimiento (YYYY-MM-DD): ").strip()
        cliente = Cliente(cedula, nombres, apellidos, telefono, fecha_nac)

    elif tipo == "empleado":
        print("\nElige al EMPLEADO que será el CLIENTE (tendrá 30% de descuento):")
        cliente = elegir_de_lista(EMPLEADOS, lambda e: f"{e.nombres} {e.apellidos} (CC {e.cedula}) - Esp: {e.servicio_asignado.descripcion}")

    else:  # administrador
        print("\nElige al ADMINISTRADOR que será el CLIENTE (tendrá 50% de descuento):")
        cliente = elegir_de_lista(ADMINS, lambda a: f"{a.nombres} {a.apellidos} (CC {a.cedula})")

    # 2) Elegir servicio
    print("\nServicios disponibles:")
    servicio = elegir_de_lista(SERVICIOS, lambda s: f"[{s.codigo}] {s.descripcion} - ${s.valor:,.0f} / {s.duracion_min} min")

    # 3) Elegir empleado APTO (misma especialidad) y distinto del cliente si el cliente es empleado
    empleados_apto = [e for e in EMPLEADOS if e.servicio_asignado and e.servicio_asignado.codigo == servicio.codigo]

    if isinstance(cliente, Empleado):
        empleados_apto = [e for e in empleados_apto if e != cliente]  # no autoatenderse

    if not empleados_apto:
        print("\n⚠️ No hay empleados aptos disponibles para este servicio.")
        return

    print("\nElige el EMPLEADO que atenderá la cita:")
    empleado = elegir_de_lista(empleados_apto, lambda e: f"{e.nombres} {e.apellidos} (Esp: {e.servicio_asignado.descripcion})")

    # 4) Fecha y hora
    fecha_hora = parsear_fecha_hora("\nFecha y hora de la cita (YYYY-MM-DD HH:MM): ")

    # 5) Asignar la cita (usa al admin1 como quien asigna)
    try:
        cita = admin1.asignar_cita(cliente, servicio, empleado, fecha_hora)
    except Exception as ex:
        print(f"\n❌ No se pudo crear la cita: {ex}")
        return

    # 6) Resultado
    print("\n✅ Cita creada correctamente:")
    print(f"   Cliente : {cliente.nombres} {cliente.apellidos}")
    print(f"   Servicio: {servicio.descripcion} - ${servicio.valor:,.0f}")
    print(f"   Empleado: {empleado.nombres} {empleado.apellidos}")
    print(f"   Cuándo  : {fecha_hora}")
    print(f"   Estado  : {cita.estado.value}")
    print(f"   A pagar : ${cita.valor_pagar:,.0f}")

    # 7) ¿Desea cancelar o marcar atendida? (opcional)
    acc = elegir_opcion("\n¿Quieres (c)ancelar, (a)tender o (n)ada? ", ["c", "a", "n"])
    if acc == "c":
        # Quien cancela: el propio cliente o un admin
        quien = elegir_opcion("¿Cancela el (c)liente o un (a)dmin? ", ["c", "a"])
        actor = cliente if quien == "c" else admin1
        ok = cita.cancelar(actor)
        print("   ->", "Cancelada ✔️" if ok else "No se pudo cancelar ❌")
    elif acc == "a":
        cita.marcar_atendida()
        print("   -> Marcada como Atendida ✔️")

    print("\nEstado final:", cita.estado.value)
    print("Gracias por usar el sistema.")

if __name__ == "__main__":
    main()
