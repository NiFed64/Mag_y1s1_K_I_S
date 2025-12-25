import numpy as np
import pywt
import matplotlib.pyplot as plt
from scipy.signal import chirp
import time

# === НАСТРОЙКИ (МЕНЯТЬ ЗДЕСЬ) ===
FS_WAVELET = 200 + np.random.randint(0, 200)  # Случайная частота дискретизации
DURATION_WAVELET = 1.0 + np.random.rand()  # 1-2 секунды
F0 = 1 + np.random.randint(0, 5)    # Начальная частота чирпа
F1 = 50 + np.random.randint(0, 50)  # Конечная частота
# ================================

# Генерация чирп-сигнала
t = np.linspace(0, DURATION_WAVELET, int(FS_WAVELET * DURATION_WAVELET))
signal = chirp(t, f0=F0, f1=F1, t1=DURATION_WAVELET, method='linear')

# Ручной CWT с вейвлетом Морле
def morlet_wavelet(t, omega0=5):
    return np.pi**(-0.25) * np.exp(1j*omega0*t) * np.exp(-t**2/2)

def cwt_manual(signal, scales, dt):
    N = len(signal)
    output = np.zeros((len(scales), N), dtype=complex)
    t_win = np.arange(-N//2, N//2) * dt
    
    for i, a in enumerate(scales):
        wavelet = morlet_wavelet(t_win / a) / np.sqrt(a)
        output[i] = np.convolve(signal, np.conj(wavelet[::-1]), mode='same') * dt
    return output

# Параметры преобразования
scales = np.arange(1, 32)
dt = 1 / FS_WAVELET

# Библиотечный CWT
coeffs_lib, _ = pywt.cwt(signal, scales, 'cmor1.5-1.0', sampling_period=dt)

# Ручной CWT
start = time.time()
coeffs_manual = cwt_manual(signal, scales, dt)
manual_time = time.time() - start

# Визуализация
plt.figure(figsize=(12, 8))
plt.subplot(2,1,1)
plt.imshow(np.abs(coeffs_lib), extent=[0, DURATION_WAVELET, scales[-1], scales[0]], 
           cmap='viridis', aspect='auto', origin='upper')
plt.title(f'pywt.cwt | Чирп: {F0}->{F1} Гц за {DURATION_WAVELET:.1f}с')
plt.ylabel('Масштаб')

plt.subplot(2,1,2)
plt.imshow(np.abs(coeffs_manual), extent=[0, DURATION_WAVELET, scales[-1], scales[0]], 
           cmap='viridis', aspect='auto', origin='upper')
plt.title(f'Ручной CWT | Время выполнения: {manual_time:.2f}с')
plt.xlabel('Время (с)')
plt.ylabel('Масштаб')
plt.tight_layout()
plt.show()
