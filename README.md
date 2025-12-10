# Gestión de Gimnasio 24h

Aplicación de escritorio para la gestión integral de un gimnasio 24 horas. Permite la administración de clientes, aparatos, reservas y pagos de mensualidades, diseñada para optimizar el control de ocupación y la gestión financiera.

## 📋 Requisitos Funcionales

El sistema cumple con los siguientes requisitos funcionales establecidos:

### 1. Gestión de Reservas y Ocupación
- **Horario 24h**: El sistema permite realizar reservas las 24 horas del día.
- **Gestión de Aparatos**: Control individualizado de cada aparato, permitiendo distinguir entre múltiples unidades del mismo tipo.
- **Sesiones de 30 min**: Las reservas se estipulan en bloques fijos de 30 minutos.
- **Control de Disponibilidad**: Validación automática para evitar solapamientos de reservas en el mismo aparato.
- **Listado de Ocupación**: Generación de informes diarios detallando horas ocupadas, aparato y cliente.

### 2. Gestión de Clientes
- **Registro de Usuarios**: Alta, baja y modificación de datos de clientes.
- **Validaciones**: Control de unicidad para DNI, Email y Teléfono.

### 3. Gestión Financiera
- **Mensualidad Fija**: Sistema configurado para una cuota mensual estandarizada.
- **Generación de Recibos**: Creación automática masiva de recibos para el mes en curso.
- **Control de Pagos**: Registro de pagos realizados y visualización del historial completo (pagados y pendientes).
- **Gestión de Morosos**: Listado específico de clientes con pagos pendientes acumulados.

---

## 🔄 Diagrama de Casos de Uso

```mermaid
usecaseDiagram
    actor "Administrador" as Admin

    package "Gestión de Clientes" {
        usecase "Registrar Cliente" as UC1
        usecase "Actualizar Cliente" as UC2
        usecase "Dar de Baja Cliente" as UC3
    }

    package "Gestión de Recursos" {
        usecase "Registrar Aparato" as UC4
        usecase "Consultar Ocupación" as UC5
    }

    package "Reservas" {
        usecase "Realizar Reserva" as UC6
        usecase "Verificar Disponibilidad" as UC7
    }

    package "Pagos" {
        usecase "Generar Recibos Mensuales" as UC8
        usecase "Registrar Pago" as UC9
        usecase "Consultar Morosos" as UC10
    }

    Admin --> UC1
    Admin --> UC2
    Admin --> UC3
    Admin --> UC4
    Admin --> UC5
    Admin --> UC6
    Admin --> UC8
    Admin --> UC9
    Admin --> UC10

    UC6 ..> UC7 : <<include>>
```

---

## 🗂 Diagrama E-R y Modelo Relacional

### Modelo Relacional Normalizado

El esquema de base de datos se encuentra normalizado para asegurar la integridad de los datos.

1.  **Cliente** (<u>id_cliente</u>, nombre, apellidos, dni, email, telefono, activo)
    *   *PK*: id_cliente
    *   *Constraints*: DNI, email y teléfono únicos.
2.  **Aparato** (<u>id_aparato</u>, nombre_tipo, numero_serie, descripcion, activo)
    *   *PK*: id_aparato
3.  **Reserva** (<u>id_reserva</u>, id_cliente*, id_aparato*, dia_semana, fecha, hora_inicio, hora_fin, estado)
    *   *PK*: id_reserva
    *   *FK*: id_cliente -> Cliente(id_cliente)
    *   *FK*: id_aparato -> Aparato(id_aparato)
4.  **Recibo** (<u>id_recibo</u>, id_cliente*, mes, anio, importe, pagado, fecha_pago, fecha_generacion)
    *   *PK*: id_recibo
    *   *FK*: id_cliente -> Cliente(id_cliente)
    *   *Constraint*: Unico (id_cliente, mes, anio)

### Diagrama Entidad-Relación (Mermaid)

```mermaid
erDiagram
    CLIENTE ||--o{ RESERVA : realiza
    CLIENTE ||--o{ RECIBO : tiene
    APARATO ||--o{ RESERVA : tiene_asignada

    CLIENTE {
        int id_cliente PK
        string nombre
        string apellidos
        string dniUK
        string email UK
        string telefono UK
        boolean activo
    }

    APARATO {
        int id_aparato PK
        string nombre_tipo
        string numero_serie
        string descripcion
        boolean activo
    }

    RESERVA {
        int id_reserva PK
        int id_cliente FK
        int id_aparato FK
        string fecha
        string hora_inicio
        string hora_fin
        string estado
    }

    RECIBO {
        int id_recibo PK
        int id_cliente FK
        int mes
        int anio
        float importe
        boolean pagado
        date fecha_pago
    }
```

## 🛠 Tecnologías Utilizadas

- **Lenguaje**: Python 3
- **Interfaz Gráfica**: Tkinter (con estilos personalizados)
- **Base de Datos**: SQLite 3
- **Arquitectura**: MVC (Modelo-Vista-Controlador)
