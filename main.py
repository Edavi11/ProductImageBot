from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, HttpUrl
from typing import Optional
from scraper import AmazonImageScraper
import uvicorn


app = FastAPI(
    title="Amazon Product Image Downloader API",
    description="API para descargar imágenes de productos de Amazon",
    version="1.0.0"
)

scraper = AmazonImageScraper()


class ProductURL(BaseModel):
    url: HttpUrl

    class Config:
        json_schema_extra = {
            "example": {
                "url": "https://www.amazon.com/dp/B08N5WRWNW"
            }
        }


@app.get("/")
async def root():
    """Endpoint raíz con información de la API"""
    return {
        "message": "Amazon Product Image Downloader API",
        "version": "1.0.0",
        "endpoints": {
            "POST /download": "Descargar imágenes de un producto",
            "GET /health": "Verificar estado de la API"
        }
    }


@app.get("/health")
async def health_check():
    """Verificar que la API esté funcionando"""
    return {"status": "healthy"}


@app.post("/download")
async def download_product_images(product: ProductURL):
    """
    Descargar todas las imágenes de un producto de Amazon

    - **url**: URL completa del producto de Amazon

    Retorna información sobre las imágenes descargadas y la ubicación del directorio
    """
    try:
        # Validate that it's an Amazon URL
        url_str = str(product.url)
        if 'amazon' not in url_str.lower():
            raise HTTPException(
                status_code=400,
                detail="La URL debe ser de un producto de Amazon"
            )

        # Scrape and download images
        result = scraper.scrape_product(url_str)

        if not result.get("success"):
            raise HTTPException(
                status_code=500,
                detail=result.get("error", "Error desconocido al procesar el producto")
            )

        return JSONResponse(
            status_code=200,
            content={
                "message": "Imágenes descargadas exitosamente",
                "data": result
            }
        )

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error interno del servidor: {str(e)}"
        )


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
