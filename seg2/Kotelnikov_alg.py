import numpy as np
import matplotlib.pyplot as plt
import time
from scipy import interpolate

# === НАСТРОЙКИ (МЕНЯТЬ ЗДЕСЬ) ===
ANALOG_FREQ = 5 + np.random.randint(0, 10)  # Случайная частота сигнала (5-15 Гц)
FS_HIGH = max(12, 2.2 * ANALOG_FREQ)  # fs > 2*f_max
FS_LOW = min(8, 0.8 * ANALOG_FREQ)    # fs < 2*f_max (алиасинг)
# ================================

# Генерация аналогового сигнала
t_cont = np.linspace(0, 1, 1000)
analog_signal = np.sin(2*np.pi*ANALOG_FREQ*t_cont)

# Дискретизация
t_high = np.linspace(0, 1, int(FS_HIGH)+1)
t_low = np.linspace(0, 1, int(FS_LOW)+1)
samples_high = np.sin(2*np.pi*ANALOG_FREQ*t_high)
samples_low = np.sin(2*np.pi*ANALOG_FREQ*t_low)

# Ручная sinc-интерполяция
def sinc_interp(x, t_disc, t_cont):
    T = t_disc[1] - t_disc[0]
    result = np.zeros_like(t_cont)
    for i, t in enumerate(t_cont):
        result[i] = np.sum(x * np.sinc((t - t_disc) / T))
    return result

# Восстановление
recon_high_manual = sinc_interp(samples_high, t_high, t_cont)
recon_low_manual = sinc_interp(samples_low, t_low, t_cont)

# Библиотечная интерполяция
f_high = interpolate.interp1d(t_high, samples_high, kind='linear', fill_value="extrapolate")
f_low = interpolate.interp1d(t_low, samples_low, kind='linear', fill_value="extrapolate")
recon_high_scipy = f_high(t_cont)
recon_low_scipy = f_low(t_cont)

# Визуализация
plt.figure(figsize=(12, 6))
plt.plot(t_cont, analog_signal, 'k', label='Аналоговый сигнал')
plt.scatter(t_high, samples_high, c='b', s=30, label=f'Корректная дискретизация (fs={FS_HIGH:.1f} Гц)')
plt.scatter(t_low, samples_low, c='r', s=30, label=f'Алиасинг (fs={FS_LOW:.1f} Гц)')
plt.plot(t_cont, recon_high_manual, 'b--', label='sinc-интерполяция (ручная)')
plt.plot(t_cont, recon_low_manual, 'r--', label='sinc с алиасингом')
plt.plot(t_cont, recon_high_scipy, 'b:', alpha=0.7, label='Линейная (scipy)')
plt.title(f'Теорема Котельникова | Частота сигнала: {ANALOG_FREQ} Гц')
plt.legend(loc='upper right')
plt.grid()
plt.show()
