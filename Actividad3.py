# Importamos las librerías necesarias
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, lfilter, freqz, firwin

# ----------------------------------------
# 1. Definición de la señal de entrada
# ----------------------------------------

# Parámetros de la señal
fs = 500  # Frecuencia de muestreo en Hz
t = np.arange(0, 1.0, 1/fs)  # Vector de tiempo de 1 segundo

# Señal compuesta de varias frecuencias (5 Hz, 50 Hz y 120 Hz)
signal = np.sin(2*np.pi*5*t) + 0.5*np.sin(2*np.pi*50*t) + 0.3*np.sin(2*np.pi*120*t)

# Ruido blanco agregado
np.random.seed(0)  # Para reproducibilidad
noise = 0.3 * np.random.randn(len(t))
signal_noisy = signal + noise

# Graficamos la señal con ruido
plt.figure(figsize=(10,4))
plt.plot(t, signal_noisy, label='Señal con ruido')
plt.title('Señal compuesta con ruido')
plt.xlabel('Tiempo [s]')
plt.ylabel('Amplitud')
plt.legend()
plt.grid()
plt.show()

# ----------------------------------------
# 2. Diseño de filtros digitales
# ----------------------------------------

# Función para diseño de filtro Butterworth
def butter_filter(cutoff, fs, btype='low', order=5):
    nyq = 0.5 * fs  # Frecuencia de Nyquist
    normal_cutoff = np.array(cutoff) / nyq  # Normalización
    b, a = butter(order, normal_cutoff, btype=btype, analog=False)
    return b, a

# Función para aplicar filtro
def apply_filter(signal, b, a):
    return lfilter(b, a, signal)

# ----------------------------------------
# 3. Filtro Pasa Bajos
# ----------------------------------------
cutoff_lp = 20  # Frecuencia de corte en Hz
b_lp, a_lp = butter_filter(cutoff_lp, fs, btype='low', order=5)
signal_lp = apply_filter(signal_noisy, b_lp, a_lp)

# Graficamos el resultado
plt.figure(figsize=(10,4))
plt.plot(t, signal_noisy, label='Original con ruido', alpha=0.5)
plt.plot(t, signal_lp, label='Filtrada pasa bajos', color='red')
plt.title('Filtro Pasa Bajos')
plt.xlabel('Tiempo [s]')
plt.ylabel('Amplitud')
plt.legend()
plt.grid()
plt.show()

# ----------------------------------------
# 4. Filtro Pasa Altos
# ----------------------------------------
cutoff_hp = 40  # Frecuencia de corte en Hz
b_hp, a_hp = butter_filter(cutoff_hp, fs, btype='high', order=5)
signal_hp = apply_filter(signal_noisy, b_hp, a_hp)

plt.figure(figsize=(10,4))
plt.plot(t, signal_noisy, label='Original con ruido', alpha=0.5)
plt.plot(t, signal_hp, label='Filtrada pasa altos', color='green')
plt.title('Filtro Pasa Altos')
plt.xlabel('Tiempo [s]')
plt.ylabel('Amplitud')
plt.legend()
plt.grid()
plt.show()

# ----------------------------------------
# 5. Filtro Pasa Banda
# ----------------------------------------
cutoff_bp = [20, 60]  # Banda de paso entre 20 y 60 Hz
b_bp, a_bp = butter_filter(cutoff_bp, fs, btype='band', order=5)
signal_bp = apply_filter(signal_noisy, b_bp, a_bp)

plt.figure(figsize=(10,4))
plt.plot(t, signal_noisy, label='Original con ruido', alpha=0.5)
plt.plot(t, signal_bp, label='Filtrada pasa banda', color='orange')
plt.title('Filtro Pasa Banda')
plt.xlabel('Tiempo [s]')
plt.ylabel('Amplitud')
plt.legend()
plt.grid()
plt.show()

# ----------------------------------------
# 6. Respuesta en frecuencia del filtro
# ----------------------------------------
w_lp, h_lp = freqz(b_lp, a_lp, worN=8000)
plt.figure(figsize=(8,4))
plt.plot(0.5*fs*w_lp/np.pi, abs(h_lp), 'b')
plt.title('Respuesta en frecuencia - Pasa Bajos')
plt.xlabel('Frecuencia [Hz]')
plt.ylabel('Ganancia')
plt.grid()
plt.show()
