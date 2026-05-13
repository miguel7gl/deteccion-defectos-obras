# Detección de defectos en obras

## Introducción
El objetivo de este proyecto es la detección de defectos en fotos de obras. La idea es poder pasar al modelo distintas imágenes de una obra y que esta identifica si existe defecto o no. El uso de esta herramienta está pensado para incorporarlo en aplicaciones de postventa, en una app que permita al propietario de la vivienda subir una incidencia con la foto del defecto y que la herramienta identifique automáticamente si existe o no defecto. Una evolución de la herramienta que no se ha realizado es la capacidad de identificar la gravedad o urgencia de un defecto para priorizar el arreglo.

## 📋 Características

*   **Detección en Tiempo Real:** Implementación de modelos optimizados para la identificación de fallas en imágenes o video.
*   **Segmentación/Clasificación:** Capacidad para distinguir entre diferentes tipos de defectos estructurales.
*   **Procesamiento de Datos:** Scripts para el preprocesamiento de imágenes de obra y aumento de datos (data augmentation).
*   **Visualización:** Herramientas para mostrar los resultados de las predicciones sobre las imágenes originales.

## 🛠️ Tecnologías Utilizadas

*   **Lenguaje:** Python
*   **Librerías Principales:** 
    *   TensorFlow / PyTorch (según el modelo utilizado)
    *   OpenCV (procesamiento de imágenes)
    *   Pandas / NumPy (manejo de datos)
    *   Matplotlib (visualización)

## 📂 Estructura del Proyecto

*   `/data`: Conjuntos de datos utilizados para el entrenamiento y validación.
*   `/models`: Arquitecturas de los modelos y pesos entrenados.
*   `/notebooks`: Cuadernos de Jupyter con experimentos y análisis de resultados.
*   `/src`: Código fuente del procesamiento y la lógica principal.

## 🚀 Instalación

1.  **Clonar el repositorio:**
    ```bash
    git clone [https://github.com/miguel7gl/deteccion-defectos-obras.git](https://github.com/miguel7gl/deteccion-defectos-obras.git)
    cd deteccion-defectos-obras
    ```

2.  **Crear un entorno virtual (opcional pero recomendado):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # En Windows: venv\Scripts\activate
    ```

3.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```
