import mysql.connector


# =========================================================
# CONEXIÓN
# =========================================================

def conectar():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="clase123",
        database="escuela_db"
    )


# =========================================================
# CREAR BASE Y TABLA INICIAL
# =========================================================

def crear_db():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("TRUNCATE TABLE estudiantes")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS estudiantes (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(100) NOT NULL,
            edad INT,
            carrera VARCHAR(100)
        )
    """)

    conn.commit()
    print("[OK] Tabla 'estudiantes' lista.")

    # Verificar si ya hay registros
    cursor.execute("SELECT COUNT(*) FROM estudiantes")
    cantidad = cursor.fetchone()[0]

    if cantidad == 0:
        datos = [
            ("Ana López", 20, "Ingeniería de Sistemas"),
            ("Carlos Ruiz", 22, "Medicina"),
            ("María Torres", 19, "Diseño Gráfico")
        ]

        cursor.executemany(
            """
            INSERT INTO estudiantes
            (nombre, edad, carrera)
            VALUES (%s, %s, %s)
            """,
            datos
        )

        conn.commit()
        print(f"[OK] {cursor.rowcount} estudiantes iniciales insertados.")

    cursor.close()
    conn.close()


# =========================================================
# EJERCICIO 1 Agregar más estudiantes
# =========================================================

def insert_01():
    conn = conectar()
    cursor = conn.cursor()

    datos = [
        ("Kerry Garcia", 23, "Ingeniería de Sistemas"),
        ("Cesar Solis", 21, "Ciencias computacionales"),
        ("Angel Gameros", 24, "Diseño de videojuegos")
    ]

    cursor.executemany(
        """
        INSERT INTO estudiantes
        (nombre, edad, carrera)
        VALUES (%s, %s, %s)
        """,
        datos
    )

    conn.commit()

    print(f"[OK] {cursor.rowcount} estudiantes insertados.")

    cursor.close()
    conn.close()


def select_01():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM estudiantes")

    for r in cursor.fetchall():
        print(r)

    cursor.close()
    conn.close()


# =========================================================
# EJERCICIO 2 SELECT con filtro (WHERE)
# =========================================================

def select_02():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT * FROM estudiantes
        WHERE carrera = %s
        """,
        ("Ingeniería de Sistemas",)
    )

    for r in cursor.fetchall():
        print(r)

    cursor.close()
    conn.close()


# =========================================================
# EJERCICIO 3 Crear una nueva tabla
# =========================================================

def create_01():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS profesores (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(100) NOT NULL,
            materia VARCHAR(100),
            email VARCHAR(100)
        )
    """)

    conn.commit()

    print("[OK] Tabla 'profesores' creada.")

    cursor.close()
    conn.close()


# =========================================================
# EJERCICIO 4 Actualizar y eliminar
# =========================================================

def update_01():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE estudiantes
        SET edad = %s
        WHERE nombre = %s
        """,
        (21, "Ana López")
    )

    conn.commit()

    print(f"[OK] {cursor.rowcount} estudiante(s) actualizado(s).")

    cursor.close()
    conn.close()


def delete_01():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM estudiantes
        WHERE nombre = %s
        """,
        ("Carlos Ruiz",)
    )

    conn.commit()

    print(f"[OK] {cursor.rowcount} estudiante(s) eliminado(s).")

    cursor.close()
    conn.close()


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    crear_db()

    print("\n--- Ejercicio 1 - Agregar más estudiantes ---")
    insert_01()
    select_01()

    print("\n--- Ejercicio 2 - SELECT con filtro (WHERE) ---")
    select_02()

    print("\n--- Ejercicio 3 - Crear una nueva tabla ---")
    create_01()

    print("\n--- Ejercicio 4 - Actualizar y eliminar ---")
    update_01()
    delete_01()
    select_01()

    print("\n[OK] Todos los queries ejecutados.")