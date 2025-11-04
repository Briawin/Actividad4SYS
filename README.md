El script simula el proceso completo de modular una señal de información (baja frecuencia) en una señal portadora (alta frecuencia) y luego analiza cómo los problemas del mundo real afectan a la señal transmitida.

Las demostraciones clave incluyen:

    Creación de Señales: Genera una señal de mensaje (senoidal de 10 Hz) y una portadora (senoidal de 250 Hz).

    Modulación AM: Implementa la modulación AM (específicamente DSB-SC, Doble Banda Lateral sin Portadora) multiplicando las dos señales.

    Análisis en Tiempo y Frecuencia:

        Muestra la señal modulada en el dominio del tiempo, donde se puede ver el "envolvente" de la información.

        Muestra la señal modulada en el dominio de la frecuencia usando la Transformada Rápida de Fourier (FFT), mostrando cómo la información se ha desplazado a las bandas laterales alrededor de la frecuencia de la portadora.

    Análisis de Canal: Simula cómo la señal se ve afectada por:

        Ruido: Adición de ruido aleatorio (ruido blanco).

        Atenuación: Pérdida de potencia de la señal.

        Distorsión: "Recorte" (clipping) de la señal, simulando un amplificador saturado.


Para ejecutar este script, necesitas tener Python 3 y las siguientes bibliotecas instaladas:

    numpy

    matplotlib

Puedes instalarlas fácilmente usando pip:
Bash

pip install numpy matplotlib


    Guarda el código de la respuesta anterior en un archivo, por ejemplo, simulacion_am.py.

    Abre tu terminal o línea de comandos.

    Navega a la carpeta donde guardaste el archivo.

    Ejecuta el script con Python:
    Bash

    python simulacion_am.py

Al ejecutar el script, se abrirán 6 ventanas de gráficos de matplotlib, una después de la otra.

¡Importante! El script se pausará con cada gráfico. Debes cerrar la ventana del gráfico actual para que el script continúe y muestre el siguiente.

Los gráficos que verás son:

    Señal de Entrada (Mensaje): La onda senoidal de baja frecuencia (10 Hz) que queremos transmitir.

    Señal Modulada (Dominio del Tiempo): La portadora de alta frecuencia cuya amplitud sigue la forma de la señal del mensaje.

    Señal Modulada (Dominio de la Frecuencia - FFT): Muestra los picos de potencia en las bandas laterales (240 Hz y 260 Hz).

    Señal Modulada con Ruido: La señal modulada "sucia" o "ruidosa".

    Señal Modulada con Atenuación: La señal modulada con una amplitud mucho más baja.

    Señal Modulada con Distorsión (Clipping): La señal modulada con las "puntas" de las ondas aplanadas.
