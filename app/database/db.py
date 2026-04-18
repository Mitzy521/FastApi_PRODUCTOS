import mysql.connector

def vinculacion():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="productos"
    )

def create_table():
    db = vinculacion()
    cursor = db.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            precio DECIMAL(10, 2) NOT NULL,
            descripcion TEXT
        );
    """)

    print("Tabla 'productos' verificada o creada exitosamente.")

    db.commit()
    cursor.close()
    db.close()

if __name__ == "__main__":
    create_table()
    print("Conexión cerrada.")