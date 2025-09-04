from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
import models
from database import SessionLocal, engine

# Crear tablas en la BD
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependencia para obtener la sesión de BD
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 1️⃣ Conteo de todos los productos
@app.get("/productos/conteo")
def contar_productos(db: Session = Depends(get_db)):
    total = db.query(func.count(models.Producto.id)).scalar()
    return {"conteo_productos": total}


# 2️⃣ Sumatoria del costo de todos los productos
@app.get("/productos/sumatoria")
def sumar_costos(db: Session = Depends(get_db)):
    suma = db.query(func.sum(models.Producto.costo)).scalar()
    return {"suma_costos": suma}


# 3️⃣ Endpoint de productos con sus detalles (relación 1 a muchos)
@app.get("/productos/detalles")
def productos_con_detalles(db: Session = Depends(get_db)):
    productos = db.query(models.Producto).all()
    resultado = []
    for p in productos:
        resultado.append({
            "id": p.id,
            "nombre": p.nombre,
            "costo": p.costo,
            "detalles": [{"id": d.id, "descripcion": d.descripcion} for d in p.detalles]
        })
    return resultado
