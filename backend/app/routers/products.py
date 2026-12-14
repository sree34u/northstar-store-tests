from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..database import get_db


router = APIRouter(
    prefix="/products",
    tags=["Products"],
)


@router.get(
    "/",
    response_model=list[schemas.ProductResponse],
)
def list_products(
    db: Session = Depends(get_db),
):

    return crud.get_products(db)


@router.post(
    "/",
    response_model=schemas.ProductResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_product(
    product: schemas.ProductCreate,
    db: Session = Depends(get_db),
):

    return crud.create_product(
        db,
        product,
    )


@router.get(
    "/{product_id}",
    response_model=schemas.ProductResponse,
)
def read_product(
    product_id: int,
    db: Session = Depends(get_db),
):

    product = crud.get_product(
        db,
        product_id,
    )

    if product is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )

    return product


@router.patch(
    "/{product_id}",
    response_model=schemas.ProductResponse,
)
def update_product(
    product_id: int,
    product: schemas.ProductUpdate,
    db: Session = Depends(get_db),
):

    updated_product = crud.update_product(
        db,
        product_id,
        product,
    )

    if updated_product is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )

    return updated_product


@router.delete(
    "/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
):

    deleted = crud.delete_product(
        db,
        product_id,
    )

    if not deleted:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )

    return Response(
        status_code=status.HTTP_204_NO_CONTENT
    )