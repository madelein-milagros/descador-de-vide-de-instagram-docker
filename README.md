# 📸 Descargador de Videos Instagram - Docker

## 📋 Descripción

Aplicación web desarrollada con **Flask** y **yt-dlp** que permite descargar videos de Instagram (Reels, Posts, IGTV).
El proyecto está completamente contenerizado con **Docker**, aplicando buenas prácticas de optimización, seguridad, multi-stage builds y versionado semántico.

---

## ✨ Características

* ✅ Descarga de videos de Instagram mediante URL
* ✅ Interfaz web intuitiva y responsive
* ✅ Historial de descargas persistente (JSON)
* ✅ 3 versiones de Dockerfile: Base, Optimizada (Alpine) y Multi-Stage
* ✅ Seguridad: Usuario no-root y `HEALTHCHECK`
* ✅ Versionado semántico y gestión de tags

---

## 📁 Estructura del Proyecto

```
sem04-practica1/
├── app.py                     # Aplicación Flask + yt-dlp
├── requirements.txt          # Dependencias Python
├── Dockerfile                # Imagen base (Debian Slim)
├── Dockerfile.optimizado     # Imagen Alpine + usuario no-root
├── Dockerfile.multistage     # Imagen multi-stage (recomendada)
├── .dockerignore             # Archivos excluidos del build
└── README.md                 # Documentación
```

---

## 🛠️ Requisitos Previos

* Docker Desktop instalado y en ejecución
* Git
* Navegador web moderno

---

## 🚀 Guía de Instalación y Ejecución

### 1. Clonar el repositorio

```bash
git clone <https://github.com/madelein-milagros/descador-de-vide-de-instagram-docker.git>
cd sem04-practica1
```

---

### 2. Versión Base (Debian Slim)

```bash
# Construir imagen
docker build -t video-downloader:v1.0 .

# Ejecutar contenedor
docker run -d -p 5000:5000 --name video-downloader-container video-downloader:v1.0
```

🌐 Accede a: http://localhost:5000

---

### 3. Versión Optimizada (Alpine)

```bash
docker build -f Dockerfile.optimizado -t video-downloader:v1.1-alpine .
```

✔ Incluye dependencias de sistema
✔ Ejecuta como usuario no-root

---

### 4. Versión Multi-Stage (Recomendada para producción)

```bash
# Construir
docker build -f Dockerfile.multistage -t video-downloader:v1.2-alpine .

# Ejecutar
docker run -d -p 5000:5000 --name video-downloader-prod video-downloader:v1.2-alpine
```

### ✅ Ventajas

* Elimina herramientas de compilación de la imagen final
* Tamaño significativamente menor
* Solo incluye lo necesario para ejecutar

---

## 📊 Comparación de Imágenes

| Tag         | Tamaño | Descripción                            |
| ----------- | ------ | -------------------------------------- |
| v1.0        | ~247MB | Imagen base Debian Slim                |
| v1.1-alpine | ~432MB | Alpine con herramientas de compilación |
| v1.2-alpine | ~136MB | Multi-stage build (solo runtime)       |

📉 **Reducción lograda:** 45% menos peso respecto a la versión base

---

## 🏷️ Versionado y Tags

```bash
# Tag semántico
docker build -t video-downloader:1.0.0 .

# Tag latest
docker tag video-downloader:1.0.0 video-downloader:latest

# Ver todos los tags
docker images video-downloader
```

### 📌 Significado de los tags:

* `1.0.0` → Versión estable inicial (MAJOR.MINOR.PATCH)
* `latest` → Última versión probada
* `v1.2-alpine` → Versión optimizada
* `v1.0`, `v1.1-alpine` → Versiones intermedias

---

## 🔍 Verificación de Funcionamiento

### Verificar contenedor activo

```bash
docker ps
```

✔ Estado debe mostrar: `Up`

---

### Revisar logs

```bash
docker logs video-downloader-container
```

✔ Debe mostrar:

```
Serving Flask app 'app'
```

---

### Probar aplicación web

1. Abrir: http://localhost:5000
2. Verificar que la interfaz cargue correctamente
3. Probar descarga con URL de Instagram
4. Revisar la pestaña "Historial"

---

### Verificar descargas

```bash
docker logs video-downloader-container | grep "200"
```

---

## 📌 Autor
Milagros Ramos

Proyecto desarrollado para el laboratorio de **Contenedores y Microservicios** 🚀
