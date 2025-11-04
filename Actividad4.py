import numpy as np
import matplotlib.pyplot as plt
from numpy.fft import fft, fftfreq

# --- Parámetros de las señales ---
Fs = 5000  # Frecuencia de muestreo
T = 1.0    # Duración total de la simulación
t = np.arange(0, T, 1/Fs) # Vector de tiempo

# Señal de información (baja frecuencia)
Am = 1.0   # Amplitud del mensaje
Fm = 10.0  # Frecuencia del mensaje (10 Hz)

# Señal portadora (alta frecuencia)
Ac = 1.0   # Amplitud de la portadora
Fc = 250.0 # Frecuencia de la portadora (250 Hz)

# --- 1. Definición de la señal de entrada ---
print("Creando la señal del mensaje...")
mensaje = Am * np.cos(2 * np.pi * Fm * t)

# --- Graficar la señal de entrada ---
print("Graficando la señal del mensaje...")
plt.figure(figsize=(10, 4))
plt.plot(t, mensaje)
plt.title('Señal de Entrada (Mensaje)')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')
plt.grid(True)
plt.xlim(0, 0.2) 
plt.show() # <-- CAMBIO: Muestra el gráfico

# --- 2. Implementación de la modulación ---
print("Realizando la modulación...")
portadora = Ac * np.cos(2 * np.pi * Fc * t)
modulada = mensaje * portadora

# --- 3. Visualización de la señal modulada ---

# --- Gráfica en el Dominio del Tiempo ---
print("Graficando la señal modulada en el tiempo...")
plt.figure(figsize=(10, 4))
plt.plot(t, modulada, label='Señal Modulada', color='blue')
plt.plot(t, mensaje, label='Envolvente (Mensaje Original)', color='red', linestyle='--')
plt.plot(t, -mensaje, color='red', linestyle='--')
plt.title('Señal Modulada (Dominio del Tiempo)')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')
plt.grid(True)
plt.xlim(0, 0.2) 
plt.legend()
plt.show() # <-- CAMBIO: Muestra el gráfico

# --- Gráfica en el Dominio de la Frecuencia (FFT) ---
print("Graficando la señal modulada en la frecuencia...")
N = len(modulada) 
Y = np.abs(fft(modulada))[:N//2] * (2/N)
f = fftfreq(N, 1/Fs)[:N//2]

plt.figure(figsize=(10, 4))
plt.plot(f, Y)
plt.title('Señal Modulada (Dominio de la Frecuencia - FFT)')
plt.xlabel('Frecuencia (Hz)')
plt.ylabel('Magnitud')
plt.grid(True)
plt.xlim(Fc - 5*Fm, Fc + 5*Fm)
plt.show() # <-- CAMBIO: Muestra el gráfico

# --- 4. Análisis de ruido y distorsión ---

# --- Escenario 1: Introducir Ruido ---
print("Añadiendo ruido...")
noise_amplitude = 0.5
ruido = noise_amplitude * np.random.randn(N)
modulada_ruidosa = modulada + ruido

plt.figure(figsize=(10, 4))
plt.plot(t, modulada_ruidosa, label='Señal con Ruido', color='purple')
plt.title('Señal Modulada con Ruido')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')
plt.grid(True)
plt.xlim(0, 0.2)
plt.show() # <-- CAMBIO: Muestra el gráfico

# --- Escenario 2: Atenuación ---
print("Simulando atenuación...")
atenuacion_factor = 0.3
modulada_atenuada = modulada * atenuacion_factor

plt.figure(figsize=(10, 4))
plt.plot(t, modulada_atenuada, label='Señal Atenuada', color='green')
plt.title('Señal Modulada con Atenuación')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')
plt.grid(True)
plt.xlim(0, 0.2)
plt.show() # <-- CAMBIO: Muestra el gráfico

# --- Escenario 3: Distorsión (Clipping) ---
print("Simulando distorsión (clipping)...")
limite_clip = 0.8
modulada_distorsionada = np.clip(modulada, -limite_clip, limite_clip)

plt.figure(figsize=(10, 4))
plt.plot(t, modulada_distorsionada, label='Señal Distorsionada', color='orange')
plt.title('Señal Modulada con Distorsión (Clipping)')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')
plt.grid(True)
plt.xlim(0, 0.2)
plt.show() # <-- CAMBIO: Muestra el gráfico

