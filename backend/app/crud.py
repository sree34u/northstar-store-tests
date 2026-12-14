from sqlalchemy.orm import Session

from . import models, schemas


def get_products(db: Session):

    return db.query(models.Product).order_by(
        models.Product.id
    ).all()


def get_product(db: Session, product_id: int):

    return db.query(models.Product).filter(
        models.Product.id == product_id
    ).first()


def create_product(
    db: Session,
    product: schemas.ProductCreate,
):

    db_product = models.Product(
        **product.model_dump()
    )

    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product


def update_product(
    db: Session,
    product_id: int,
    product: schemas.ProductUpdate,
):

    db_product = get_product(db, product_id)

    if db_product is None:
        return None

    update_data = product.model_dump(
        exclude_unset=True
    )

    for field, value in update_data.items():

        setattr(
            db_product,
            field,
            value,
        )

    db.commit()
    db.refresh(db_product)

    return db_product


def delete_product(
    db: Session,
    product_id: int,
):

    db_product = get_product(db, product_id)

    if db_product is None:
        return False

    db.delete(db_product)
    db.commit()

    return True