from sqlalchemy import Boolean, Column, Integer, Numeric, String, Text

from .database import Base


class Product(Base):

    __tablename__ = "products"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    name = Column(
        String(150),
        nullable=False,
    )

    description = Column(
        Text,
        nullable=True,
    )

    price = Column(
        Numeric(10, 2),
        nullable=False,
    )

    in_stock = Column(
        Boolean,
        nullable=False,
        default=True,
    )