from fastapi import FastAPI

from .routers import products


app = FastAPI(
    title="Northstar API",
    description="API test target for the Northstar SDET project",
    version="1.0.0",
)


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": "northstar-api",
    }


app.include_router(products.router)