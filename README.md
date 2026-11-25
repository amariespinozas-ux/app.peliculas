
# 🍿 PequeCine

## Descripción

PequeCine es una aplicación web infantil desarrollada con Python y Flask. Su objetivo es ofrecer un espacio donde los usuarios puedan descubrir dibujos animados, series y películas infantiles.

## Funcionalidades

- Catálogo de contenidos infantiles.
- Buscador por nombre.
- Filtro por categorías.
- Página de detalles de cada contenido.
- Página de reproducción de vídeos autorizados.
- Sistema de favoritos.
- Interfaz adaptable a dispositivos móviles.

## Tecnologías

- Python
- Flask
- HTML5
- CSS3
- JavaScript

## Requisitos

- Python 3.10 o superior.
- pip.

## Instalación

1. Clonar el repositorio:

   ```bash
   git clone URL_DE_TU_REPOSITORIO
   ```

2. Entrar en la carpeta:

   ```bash
   cd pequecine
   ```

3. Crear entorno virtual:

   ```bash
   python -m venv venv
   ```

4. Activar el entorno virtual en Windows:

   ```bash
   venv\Scripts\activate
   ```

5. Instalar dependencias:

   ```bash
   pip install -r requirements.txt
   ```

## Ejecutar la aplicación

```bash
python app.py
```

Abrir el navegador:

http://127.0.0.1:5000

## Estructura del proyecto

- app.py: lógica principal de la aplicación.
- requirements.txt: dependencias.
- templates/: páginas HTML.
- static/css/: estilos.
- static/js/: funcionalidades.
- static/img/: imágenes del proyecto.

## Almacenamiento

Los contenidos iniciales se encuentran definidos en app.py.
Los favoritos se guardan en el almacenamiento local del navegador.

## Reproducción

El reproductor está preparado para enlaces de vídeo autorizados. Los contenidos sin enlace configurado muestran un mensaje de disponibilidad.

## Autor

Proyecto académico de desarrollo web.
## Instalación y ejecución

1. Clonar el repositorio.
2. Crear un entorno virtual:
   python -m venv .venv
3. Activar el entorno virtual.
4. Instalar dependencias:
   pip install -r requirements.txt
5. Ejecutar la aplicación:
   python app.py
6. Abrir http://127.0.0.1:5000 en el navegador.