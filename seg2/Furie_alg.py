import numpy as np
import matplotlib.pyplot as plt
import time

# === НАСТРОЙКИ ГЕНЕРАЦИИ СИГНАЛА (МЕНЯТЬ ЗДЕСЬ) ===
FS = np.random.randint(800, 1200)  # Случайная частота дискретизации
DURATION = 0.5 + np.random.rand() * 0.5  # Длительность от 0.5 до 1.0 с
FREQ_COMPONENTS = [50 + np.random.randint(0, 50), 120 + np.random.randint(0, 80)]  # Случайные частоты
AMP_COMPONENTS = [1.0, 0.3 + np.random.rand()*0.7]  # Случайные амплитуды
# =================================================

# Генерация сигнала при каждом запуске
t = np.linspace(0, DURATION, int(FS*DURATION), endpoint=False)
signal = sum(amp * np.sin(2*np.pi*freq*t) for amp, freq in zip(AMP_COMPONENTS, FREQ_COMPONENTS))

# Ручная DFT (O(N^2))
def dft(x):
    N = len(x)
    X = np.zeros(N, dtype=complex)
    for k in range(N):
        for n in range(N):
            X[k] += x[n] * np.exp(-2j * np.pi * k * n / N)
    return X

def idft(X):
    N = len(X)
    x = np.zeros(N, dtype=complex)
    for n in range(N):
        for k in range(N):
            x[n] += X[k] * np.exp(2j * np.pi * k * n / N)
        x[n] /= N
    return x.real

# Сравнение методов
start = time.time()
fft_lib = np.fft.fft(signal)
lib_time = time.time() - start

start = time.time()
fft_manual = dft(signal)
manual_time = time.time() - start

# Восстановление сигнала
recon_lib = np.fft.ifft(fft_lib).real
recon_manual = idft(fft_manual)

# Визуализация
plt.figure(figsize=(12, 8))
plt.subplot(2,1,1)
plt.plot(np.abs(fft_lib[:len(fft_lib)//2]), 'b', label='numpy FFT')
plt.plot(np.abs(fft_manual[:len(fft_manual)//2]), 'r--', label='Ручная DFT', alpha=0.7)
plt.title(f'Спектры (Частоты: {FREQ_COMPONENTS} Гц | fs={FS} Гц)')
plt.xlabel('Индекс частоты')
plt.legend()

plt.subplot(2,1,2)
plt.plot(t, signal, 'k', alpha=0.5, label='Исходный сигнал')
plt.plot(t, recon_lib, 'b', label=f'numpy (время={lib_time:.5f}с)')
plt.plot(t, recon_manual, 'r--', label=f'Ручная (время={manual_time:.2f}с)')
plt.title('Восстановленные сигналы')
plt.legend()
plt.tight_layout()
plt.show()
