from pydantic import BaseModel

class Producto(BaseModel):
    id: int
    name: str
    precio: float
    descripcion: str