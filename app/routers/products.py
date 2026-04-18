from fastapi import APIRouter, HTTPException
from app.models.producto import Producto
from app.database.db import vinculacion

router = APIRouter()

@router.get("/productos")
def get_productos():
    db = vinculacion()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()
    cursor.close()
    db.close()
    return productos

@router.post("/productos")
def create_producto(producto: Producto):
    db = vinculacion()
    cursor = db.cursor()
    query = "INSERT INTO productos (name, precio, descripcion) VALUES (%s, %s, %s)"
    cursor.execute(query, (producto.name, producto.precio, producto.descripcion))
    db.commit()
    cursor.close()
    db.close()
    return {"message": "Producto creado con éxito"}

@router.get("/productos/{producto_id}")
def get_producto(producto_id: int):
    db = vinculacion()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM productos WHERE id = %s", (producto_id,))
    producto = cursor.fetchone()
    cursor.close()
    db.close()
    if producto:
        return producto
    raise HTTPException(status_code=404, detail="Producto no encontrado")

@router.delete("/productos/{producto_id}")
def delete_producto(producto_id: int):
    db = vinculacion()
    cursor = db.cursor()
    cursor.execute("DELETE FROM productos WHERE id = %s", (producto_id,))
    db.commit()
    cursor.close()
    db.close()
    return {"message": "Producto eliminado"}

@router.put("/productos/{producto_id}")
def update_producto(producto_id: int, producto: Producto):
    db = vinculacion()
    cursor = db.cursor()
    query = "UPDATE productos SET name=%s, precio=%s, descripcion=%s WHERE id=%s"
    cursor.execute(query, (producto.name, producto.precio, producto.descripcion, producto_id))
    db.commit()
    cursor.close()
    db.close()
    return {"message": "Producto actualizado"}