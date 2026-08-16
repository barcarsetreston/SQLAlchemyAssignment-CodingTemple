from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    ForeignKey,
    Boolean
)
from sqlalchemy.orm import declarative_base, sessionmaker, relationship


# ==========================================
# Setup
# ==========================================

engine = create_engine("sqlite:///shop.db")

Base = declarative_base()

Session = sessionmaker(bind=engine)
session = Session()


# ==========================================
# Define Tables
# ==========================================

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String, unique=True)

    # One User can have many Orders
    orders = relationship("Order", back_populates="user")


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    price = Column(Integer)

    # One Product can appear in many Orders
    orders = relationship("Order", back_populates="product")


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer)

    # Bonus: True = shipped, False = not shipped
    status = Column(Boolean, default=False)

    # Relationships
    user = relationship("User", back_populates="orders")
    product = relationship("Product", back_populates="orders")


# ==========================================
# Create Tables
# ==========================================

Base.metadata.create_all(engine)


# ==========================================
# Insert Data
# ==========================================

# ----- Users -----

user1 = User(
    name="John Price",
    email="john@example.com"
)

user2 = User(
    name="Soap MacTavish",
    email="soap@example.com"
)

session.add(user1)
session.add(user2)
session.commit()


# ----- Products -----

product1 = Product(
    name="Gaming PC",
    price=1500
)

product2 = Product(
    name="Keyboard",
    price=80
)

product3 = Product(
    name="Mouse",
    price=40
)

session.add(product1)
session.add(product2)
session.add(product3)
session.commit()


# ----- Orders -----

order1 = Order(
    user_id=user1.id,
    product_id=product1.id,
    quantity=1,
    status=False
)

order2 = Order(
    user_id=user1.id,
    product_id=product2.id,
    quantity=2,
    status=True
)

order3 = Order(
    user_id=user2.id,
    product_id=product3.id,
    quantity=3,
    status=False
)

order4 = Order(
    user_id=user2.id,
    product_id=product1.id,
    quantity=1,
    status=True
)

session.add(order1)
session.add(order2)
session.add(order3)
session.add(order4)
session.commit()


# ==========================================
# Retrieve All Users
# ==========================================

print("\n--- ALL USERS ---")

users = session.query(User).all()

for user in users:
    print(
        f"ID: {user.id} | "
        f"Name: {user.name} | "
        f"Email: {user.email}"
    )


# ==========================================
# Retrieve All Products
# ==========================================

print("\n--- ALL PRODUCTS ---")

products = session.query(Product).all()

for product in products:
    print(
        f"Product: {product.name} | "
        f"Price: ${product.price}"
    )


# ==========================================
# Retrieve All Orders
# ==========================================

print("\n--- ALL ORDERS ---")

orders = session.query(Order).all()

for order in orders:
    print(
        f"User: {order.user.name} | "
        f"Product: {order.product.name} | "
        f"Quantity: {order.quantity}"
    )


# ==========================================
# Update a Product's Price
# ==========================================

print("\n--- UPDATE PRODUCT PRICE ---")

product_to_update = session.query(Product).filter_by(
    name="Keyboard"
).first()

if product_to_update:
    product_to_update.price = 85
    session.commit()

    print(
        f"Updated {product_to_update.name} price "
        f"to ${product_to_update.price}"
    )


# ==========================================
# Bonus: Count Orders Per User
# ==========================================

print("\n--- ORDERS PER USER ---")

users = session.query(User).all()

for user in users:
    print(
        f"{user.name} has "
        f"{len(user.orders)} order(s)"
    )


# ==========================================
# Bonus: Retrieve Unshipped Orders
# ==========================================

print("\n--- UNSHIPPED ORDERS ---")

unshipped_orders = session.query(Order).filter_by(
    status=False
).all()

for order in unshipped_orders:
    print(
        f"User: {order.user.name} | "
        f"Product: {order.product.name} | "
        f"Quantity: {order.quantity}"
    )


# ==========================================
# Delete a User by ID
# ==========================================

print("\n--- DELETE USER ---")

user_to_delete = session.query(User).filter_by(
    id=2
).first()

if user_to_delete:
    session.delete(user_to_delete)
    session.commit()

    print(
        f"Deleted user: {user_to_delete.name}"
    )


# ==========================================
# Close Session
# ==========================================

session.close()