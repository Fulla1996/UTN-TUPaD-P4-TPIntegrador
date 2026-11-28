from decimal import Decimal

import bcrypt
from dotenv import load_dotenv
from sqlmodel import Session, select

from app.core.config import settings
from app.core.database import create_db_and_tables, engine
from app.modules.categorias.model import Categoria
from app.modules.pedidos.model import Pedido  # noqa: F401
from app.modules.productos.model import Producto
from app.modules.usuarios.enums import Rol
from app.modules.usuarios.model import Usuario

load_dotenv()

def seed_admin(session: Session) -> None:
    email = settings.ADMIN_EMAIL
    password = settings.ADMIN_PASSWORD

    if not email or not password:
        raise RuntimeError(
            "ADMIN_EMAIL y ADMIN_PASSWORD deben estar definidos en el .env"
        )

    if len(password) < 8:
        raise RuntimeError(
            "La contraseña del administrador debe tener al menos 8 caracteres."
        )

    usuario = session.exec(
        select(Usuario).where(Usuario.username == "admin")
    ).first()

    if usuario is None:
        hashed_password = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt(rounds=12),
        ).decode("utf-8")

        usuario = Usuario(
            username="admin",
            full_name="Administrador del sistema",
            email=email,
            hashed_password=hashed_password,
            role=Rol.ADMIN,
        )

        session.add(usuario)
        print("Administrador creado.")
    else:
        print("El administrador ya existe.")

def seed_categorias(session: Session) -> dict[str, Categoria]:
    categorias_data = [
        {
            "nombre": "Hamburguesas",
            "descripcion": "Hamburguesas artesanales y opciones clásicas.",
        },
        {
            "nombre": "Pizzas",
            "descripcion": "Pizzas elaboradas con ingredientes frescos.",
        },
        {
            "nombre": "Bebidas",
            "descripcion": "Bebidas frías para acompañar tus comidas.",
        },
    ]

    categorias: dict[str, Categoria] = {}

    for data in categorias_data:
        categoria = session.exec(
            select(Categoria).where(
                Categoria.nombre == data["nombre"]
            )
        ).first()

        if categoria is None:
            categoria = Categoria(
                nombre=data["nombre"],
                descripcion=data["descripcion"],
            )
            session.add(categoria)
            session.flush()
            print(f"Categoría creada: {categoria.nombre}")

        categorias[categoria.nombre] = categoria

    return categorias


def seed_productos(
    session: Session,
    categorias: dict[str, Categoria],
) -> None:
    productos_data = [
        {
            "categoria": "Hamburguesas",
            "nombre": "Hamburguesa Clásica",
            "descripcion": "Hamburguesa con carne, lechuga, tomate y queso.",
            "precio_base": Decimal("8500.00"),
            "stock": 20,
            "imagen_url": "https://imgs.search.brave.com/oU7uxU_faYpqtxME_oMPtkmA7FaeV08gqugTAue_0ec/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9zdDIu/ZGVwb3NpdHBob3Rv/cy5jb20vNTI2MDkw/MS84Mjk3L2kvNDUw/L2RlcG9zaXRwaG90/b3NfODI5NzQ2ODYt/c3RvY2stcGhvdG8t/cGVyZmVjdC1oYW1i/dXJnZXItY2xhc3Np/Yy1idXJnZXItYW1l/cmljYW4uanBn"
        },
        {
            "categoria": "Hamburguesas",
            "nombre": "Hamburguesa Doble",
            "descripcion": "Hamburguesa con doble carne y doble queso.",
            "precio_base": Decimal("11000.00"),
            "stock": 15,
            "imagen_url": "https://imgs.search.brave.com/5YhBi6LlE7_kwE1tgfYecn2kYZtR7OBXmV-rCT40qWE/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9pbWcu/bWFnbmlmaWMuY29t/L3BzZC1ncmF0aXMv/ZGVsaWNpb3NhLWhh/bWJ1cmd1ZXNhLWRv/YmxlLXF1ZXNvLWRl/cnJldGlkby1sZWNo/dWdhXzg0NDQzLTc4/Mzk3LmpwZz9zZW10/PWFpc190ZXN0X2Im/dz03NDAmcT04MA"
        },
        {
            "categoria": "Hamburguesas",
            "nombre": "Hamburguesa BBQ",
            "descripcion": "Hamburguesa con salsa barbacoa y cebolla caramelizada.",
            "precio_base": Decimal("10500.00"),
            "stock": 12,
            "imagen_url": "https://imgs.search.brave.com/Hk35qdAukYpx8y3R6qR0calXAOWjx_Z5q83iQH8gCa0/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly90aHVt/YnMuZHJlYW1zdGlt/ZS5jb20vYi9oYW1i/dXJndWVzYS1kZS10/ZXJuZXJhLWJicS1w/cmVtaXVtLWNvbi1x/dWVzby1mdW5kaWRv/LWxhLXBhcnJpbGxh/LXNvYnJlLWxsYW1h/LWFiaWVydGEtcHJl/c2VudGFjaSVDMyVC/M24tZ291cm1ldC1w/YXJhLXVuLW1lbiVD/MyVCQS00MjU2OTk5/MTAuanBn"
        },
        {
            "categoria": "Pizzas",
            "nombre": "Pizza Muzarella",
            "descripcion": "Pizza clásica con salsa de tomate y mozzarella.",
            "precio_base": Decimal("12000.00"),
            "stock": 18,
            "imagen_url": "https://imgs.search.brave.com/DBoC4WfUS8iZcZ4iYv18rhzsNhg6pa4hol3lbUw1bJU/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9pbWcu/bWFnbmlmaWMuY29t/L2ZvdG8tZ3JhdGlz/L3BpenphLW1hcmdo/ZXJpdGEtcmVjaWVu/LWhvcm5lYWRhLXF1/ZXNvLW1venphcmVs/bGEtaG9qYXMtYWxi/YWhhY2FfOTk3NS0x/MjQ4NDcuanBnP3Nl/bXQ9YWlzX2h5YnJp/ZCZ3PTc0MCZxPTgw"
        },
        {
            "categoria": "Pizzas",
            "nombre": "Pizza Napolitana",
            "descripcion": "Pizza con mozzarella, tomate y ajo.",
            "precio_base": Decimal("13500.00"),
            "stock": 14,
            "imagen_url": "https://imgs.search.brave.com/UKfUMRZn9P0O_39sMB4urEEMa2U7OI_JD4o5WmsREMA/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly93d3cu/bGFlc3Bhbm9sYWFj/ZWl0ZXMuY29tL3dw/LWNvbnRlbnQvdXBs/b2Fkcy8yMDI2LzA1/L3BpenphLWFsLWFq/by1jb24tdG9tYXRl/cy1mcmVzY29zLWNh/YmVjZXJhLTE5MjAu/d2VicA"
        },
        {
            "categoria": "Pizzas",
            "nombre": "Pizza Especial",
            "descripcion": "Pizza con mozzarella, jamón y morrones.",
            "precio_base": Decimal("15000.00"),
            "stock": 10,
            "imagen_url": "https://imgs.search.brave.com/XUODgEYP9kYBHW-ZuRDMz6SzywZ12JLG7p_dvWYpzHA/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9tZWRp/YS1jZG4udHJpcGFk/dmlzb3IuY29tL21l/ZGlhL3Bob3RvLW8v/MGUvMGEvMjcvMDUv/cGl6emEtZXNwZWNp/YWwtc2Fsc2EuanBn"
        },
        {
            "categoria": "Bebidas",
            "nombre": "Agua Mineral",
            "descripcion": "Agua mineral sin gas de 500 ml.",
            "precio_base": Decimal("1800.00"),
            "stock": 30,
            "imagen_url": "https://imgs.search.brave.com/KTd-kvN51JHOomFQBSmYVxUDtkFcN0NMArt7XZVkHeM/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9pbWcu/ZnJlZXBpay5jb20v/cHJlbWl1bS1waG90/by9ib3R0bGUtbWlu/ZXJhbC13YXRlci1n/bGFzcy13aXRoLWlj/ZS1jdWJlcy1pc29s/YXRlZF84MDUxMC01/MzAuanBnP3NlbXQ9/YWlzX2luY29taW5n/Jnc9NzQwJnE9ODA"
        },
        {
            "categoria": "Bebidas",
            "nombre": "Gaseosa Cola",
            "descripcion": "Gaseosa cola de 500 ml.",
            "precio_base": Decimal("2500.00"),
            "stock": 25,
            "imagen_url": "https://imgs.search.brave.com/LHmVtpP4C7E_6sPPXI9crAX5nfdWCKfMgbol1T2Sjgo/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9jYXJy/ZWZvdXJhci52dGV4/YXNzZXRzLmNvbS9h/cnF1aXZvcy9pZHMv/NjkzMDM1LTgwMC1h/dXRvP3Y9NjM4OTE3/NDc3Mzc3MTcwMDAw/JndpZHRoPTgwMCZo/ZWlnaHQ9YXV0byZh/c3BlY3Q9dHJ1ZQ"
        },
        {
            "categoria": "Bebidas",
            "nombre": "Jugo de Naranja",
            "descripcion": "Jugo de naranja de 500 ml.",
            "precio_base": Decimal("2200.00"),
            "stock": 20,
            "imagen_url": "https://imgs.search.brave.com/qlCBQ9k29hMLnRsMvLH1uy04MIuRbFgSekTcYtdKSsQ/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9tZWRp/YS5nZXR0eWltYWdl/cy5jb20vaWQvNTk0/ODM4NTk3L2VzL2Zv/dG8vb3JhbmdlLWp1/aWNlLWFuZC1mcmVz/aC1vcmFuZ2UuanBn/P3M9NjEyeDYxMiZ3/PTAmaz0yMCZjPV8t/Z0J0YmNLWXhSN1gy/a1M0bllnSzlidkJm/WndUeWNzOXJyUFh4/NTROZnc9"
        },
    ]

    for data in productos_data:
        nombre = data["nombre"]

        producto = session.exec(
            select(Producto).where(Producto.nombre == nombre)
        ).first()

        if producto is not None:
            print(f"El producto ya existe: {nombre}")
            continue

        categoria = categorias[data["categoria"]]

        if categoria.id is None:
            raise RuntimeError(
                f"No se pudo obtener el ID de la categoría {categoria.nombre}."
            )

        producto = Producto(
            categoria_id=categoria.id,
            nombre=nombre,
            descripcion=data["descripcion"],
            precio_base=data["precio_base"],
            stock=data["stock"],
            disponible=True,
            activo=True,
            imagen_url=data["imagen_url"]
        )

        session.add(producto)
        print(f"Producto creado: {nombre}")


def seed() -> None:

    create_db_and_tables()
    with Session(engine) as session:
        try:
            seed_admin(session)
            categorias = seed_categorias(session)
            seed_productos(session, categorias)

            session.commit()
            print("\nSeed ejecutado correctamente.")

        except Exception:
            session.rollback()
            raise


if __name__ == "__main__":
    seed()