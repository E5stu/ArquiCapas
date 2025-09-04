from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

# Tabla Producto
class Producto(Base):
    __tablename__ = "productos"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    costo = Column(Float)

    # Relación 1 a muchos con Detalle
    detalles = relationship("Detalle", back_populates="producto")


# Tabla Detalle (relación 1 a muchos)
class Detalle(Base):
    __tablename__ = "detalles"
    id = Column(Integer, primary_key=True, index=True)
    descripcion = Column(String)
    producto_id = Column(Integer, ForeignKey("productos.id"))

    producto = relationship("Producto", back_populates="detalles")
