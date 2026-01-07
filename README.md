# CursorChaos 

Es un experimento visual interactivo desarrollado en **Python** que utiliza **Tkinter** para renderizar animaciones en pantalla completa. 
Es una mezcla entre **simulación de partículas**, **efectos visuales**, **screensaver interactivo** y **caos controlado**.

---

##  Características

- Pantalla completa y siempre encima de otras ventanas
- Seguimiento en tiempo real del cursor del mouse
- Sistema de partículas con:
  - Separación entre objetos
  - Movimiento suave
  - Multiplicación dinámica
- Efectos de explosión animados:
  - Núcleo
  - Ondas expansivas
  - Fragmentos
  - Humo
- Renderizado en tiempo real usando `Canvas`
- Código 100% en Python

---

##  Comportamiento tipo “virus” (experimental)

Este proyecto **NO es un virus real**, **NO se propaga**, **NO modifica archivos** ni accede al sistema.

Sin embargo:

>  **Si se aumenta significativamente la cantidad máxima de `balls`, el programa puede comportarse como un “virus visual” o “virus de rendimiento”.**

Esto significa que:
- Las partículas pueden **multiplicarse de forma explosiva**
- El consumo de **CPU y memoria aumenta rápidamente**
- El sistema puede volverse **lento o poco responsivo**
- Puede ser difícil cerrar la aplicación sin forzar el cierre

Este comportamiento es **intencional** y forma parte del carácter experimental del proyecto.

 **Se recomienda usarlo solo con fines educativos, visuales o de demostración.**

---

##  Requisitos

Instala las dependencias necesarias:

```bash
pip install pyautogui pillow
