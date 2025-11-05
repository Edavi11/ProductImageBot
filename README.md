# 🖼️ Amazon Product Image Downloader API

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green.svg)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

API REST construida con FastAPI para descargar automáticamente todas las imágenes de productos de Amazon. Extrae imágenes en alta resolución y las organiza en directorios estructurados por producto.

## 📋 Tabla de Contenidos

- [Características](#-características)
- [Tecnologías](#-tecnologías)
- [Requisitos](#-requisitos)
- [Instalación](#-instalación)
- [Uso](#-uso)
- [Documentación de la API](#-documentación-de-la-api)
- [Ejemplos de Uso](#-ejemplos-de-uso)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Arquitectura](#-arquitectura)
- [Notas Importantes](#-notas-importantes)
- [Limitaciones](#-limitaciones)
- [Roadmap](#-roadmap)
- [Contribuciones](#-contribuciones)
- [Licencia](#-licencia)

## ✨ Características

- 🚀 **API REST rápida** construida con FastAPI
- 📥 **Descarga automática** de todas las imágenes de un producto
- 🗂️ **Organización inteligente** por producto (ASIN o hash)
- 🖼️ **Extracción en alta resolución** de imágenes
- 🔍 **Múltiples métodos de extracción** para máxima cobertura
- 📚 **Documentación interactiva** con Swagger UI
- ✅ **Validación de URLs** con Pydantic
- 🛡️ **Manejo robusto de errores**
- 📦 **Fácil de desplegar** y usar

## 🛠️ Tecnologías

- **FastAPI** - Framework web moderno y rápido
- **Uvicorn** - Servidor ASGI de alto rendimiento
- **BeautifulSoup4** - Parsing y extracción de HTML
- **Requests** - Cliente HTTP para descargas
- **Pydantic** - Validación de datos
- **lxml** - Parser XML/HTML rápido

## 📦 Requisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Conexión a internet

## 🚀 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/ProductImgBot.git
cd ProductImgBot
```

### 2. Crear entorno virtual (recomendado)

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux/Mac:**
```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

## 💻 Uso

### Iniciar el servidor

```bash
python main.py
```

El servidor se iniciará en `http://localhost:8000`

### Acceder a la documentación interactiva

Una vez que el servidor esté corriendo, puedes acceder a:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

Aquí podrás probar la API directamente desde el navegador y ver todos los endpoints disponibles.

## 📚 Documentación de la API

### Endpoints

#### `GET /`
Información general de la API y endpoints disponibles.

**Response:**
```json
{
  "message": "Amazon Product Image Downloader API",
  "version": "1.0.0",
  "endpoints": {
    "POST /download": "Descargar imágenes de un producto",
    "GET /health": "Verificar estado de la API"
  }
}
```

#### `GET /health`
Verificar el estado del servidor.

**Response:**
```json
{
  "status": "healthy"
}
```

#### `POST /download`
Descargar todas las imágenes de un producto de Amazon.

**Request Body:**
```json
{
  "url": "https://www.amazon.com/dp/B08N5WRWNW"
}
```

**Response (éxito):**
```json
{
  "message": "Imágenes descargadas exitosamente",
  "data": {
    "success": true,
    "product_id": "B08N5WRWNW",
    "directory": "product_images/B08N5WRWNW",
    "total_images": 7,
    "downloaded_images": 7,
    "images": [
      {
        "filename": "image_1.jpg",
        "url": "https://..."
      },
      {
        "filename": "image_2.jpg",
        "url": "https://..."
      }
    ]
  }
}
```

**Response (error):**
```json
{
  "detail": "La URL debe ser de un producto de Amazon"
}
```

## 🔧 Ejemplos de Uso

### Usando cURL

```bash
curl -X POST "http://localhost:8000/download" \
  -H "Content-Type: application/json" \
  -d "{\"url\": \"https://www.amazon.com/dp/B08N5WRWNW\"}"
```

### Usando Python

```python
import requests

url = "http://localhost:8000/download"
data = {
    "url": "https://www.amazon.com/dp/B08N5WRWNW"
}

response = requests.post(url, json=data)
result = response.json()

if response.status_code == 200:
    print(f"✅ Descargadas {result['data']['downloaded_images']} imágenes")
    print(f"📁 Ubicación: {result['data']['directory']}")
else:
    print(f"❌ Error: {result['detail']}")
```

### Usando JavaScript/Fetch

```javascript
fetch('http://localhost:8000/download', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    url: 'https://www.amazon.com/dp/B08N5WRWNW'
  })
})
.then(response => response.json())
.then(data => {
  if (data.data && data.data.success) {
    console.log(`✅ Descargadas ${data.data.downloaded_images} imágenes`);
    console.log(`📁 Ubicación: ${data.data.directory}`);
  } else {
    console.error(`❌ Error: ${data.detail}`);
  }
})
.catch(error => console.error('Error:', error));
```

### Usando Node.js (axios)

```javascript
const axios = require('axios');

async function downloadImages() {
  try {
    const response = await axios.post('http://localhost:8000/download', {
      url: 'https://www.amazon.com/dp/B08N5WRWNW'
    });
    
    console.log(`✅ Descargadas ${response.data.data.downloaded_images} imágenes`);
    console.log(`📁 Ubicación: ${response.data.data.directory}`);
  } catch (error) {
    console.error(`❌ Error: ${error.response?.data?.detail || error.message}`);
  }
}

downloadImages();
```

## 📁 Estructura del Proyecto

```
ProductImgBot/
│
├── main.py                 # Aplicación FastAPI principal
├── scraper.py              # Clase AmazonImageScraper
├── requirements.txt        # Dependencias del proyecto
├── README.md               # Este archivo
│
└── product_images/         # Directorio donde se guardan las imágenes
    ├── B08N5WRWNW/         # Carpeta por producto (ASIN)
    │   ├── image_1.jpg
    │   ├── image_2.jpg
    │   └── ...
    └── B07XYZ1234/
        ├── image_1.jpg
        └── ...
```

## 🏗️ Arquitectura

### Flujo de Procesamiento

1. **Validación**: El endpoint valida que la URL sea de Amazon usando Pydantic
2. **Extracción de ID**: Se extrae el ASIN de la URL o se genera un hash único
3. **Descarga HTML**: Se obtiene el contenido HTML de la página del producto
4. **Extracción de URLs**: Se utilizan 5 métodos diferentes para encontrar todas las URLs de imágenes
5. **Conversión a alta resolución**: Las URLs de imágenes pequeñas se convierten a versión de alta resolución
6. **Descarga**: Se descargan todas las imágenes en streaming
7. **Organización**: Las imágenes se guardan en directorios organizados por producto

### Métodos de Extracción de Imágenes

El scraper utiliza múltiples métodos para maximizar la cobertura:

1. **Método 1**: Busca imágenes en el bloque `#imageBlock`
2. **Método 2**: Extrae URLs de atributos `data-old-hires`
3. **Método 3**: Busca la imagen principal `#landingImage`
4. **Método 4**: Parsea scripts JavaScript con `imageGalleryData`
5. **Método 5**: Extrae datos de `colorImages` y `altImages` en scripts

## ⚠️ Notas Importantes

- **Rate Limiting**: Amazon puede bloquear solicitudes si se hacen demasiadas peticiones en poco tiempo. Se recomienda usar con moderación.
- **Headers de Navegador**: La API usa headers de navegador para evitar bloqueos básicos, pero no garantiza protección completa.
- **Calidad de Imágenes**: Algunas imágenes pueden no estar disponibles en alta resolución dependiendo del producto.
- **Cambios en Amazon**: El scraping puede fallar si Amazon cambia la estructura de sus páginas HTML.
- **Tiempo de Respuesta**: El tiempo de descarga depende del número de imágenes y la velocidad de conexión.

## 🚫 Limitaciones

- Solo funciona con URLs de productos de Amazon
- Requiere conexión a internet activa
- No garantiza extracción del 100% de las imágenes en todos los casos
- Amazon podría bloquear el acceso si detecta scraping excesivo
- No soporta otros sitios de e-commerce (solo Amazon)

## 🗺️ Roadmap

### Mejoras Futuras

- [ ] Soporte para múltiples URLs en una sola petición
- [ ] Sistema de cache para evitar descargas duplicadas
- [ ] Opción para seleccionar calidad de imagen
- [ ] Soporte para otros sitios de e-commerce (eBay, MercadoLibre, etc.)
- [ ] Rate limiting integrado
- [ ] Sistema de colas para procesamiento asíncrono
- [ ] Soporte para descarga de videos de productos
- [ ] Integración con bases de datos para tracking
- [ ] API de búsqueda de productos por imagen
- [ ] Webhook para notificaciones de descarga completada

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Si deseas contribuir al proyecto:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

### Guías de Contribución

- Mantén el código limpio y bien documentado
- Sigue las convenciones de Python (PEP 8)
- Agrega tests para nuevas funcionalidades
- Actualiza la documentación cuando sea necesario

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 👤 Autor

**Tu Nombre**

- GitHub: [@tu-usuario](https://github.com/tu-usuario)
- Email: tu-email@ejemplo.com

## 🙏 Agradecimientos

- [FastAPI](https://fastapi.tiangolo.com/) - Por el excelente framework
- [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/) - Por facilitar el parsing HTML
- Todos los contribuidores que ayudan a mejorar este proyecto

---

⭐ Si este proyecto te resultó útil, considera darle una estrella en GitHub!
