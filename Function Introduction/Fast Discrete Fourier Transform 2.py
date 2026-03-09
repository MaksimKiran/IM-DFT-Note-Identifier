import numpy as np
from scipy.io import wavfile
import matplotlib.pyplot as plt

rate, data = wavfile.read("GuitarChord-EbMinor7.wav")

if data.ndim > 1:
    data = data[:, 0]

data = data.astype(np.float32)
data /= np.max(np.abs(data))

# Издвојуваме сегмент од средина на аудиото
N = 4096  # должина на сегментот
start_idx = len(data) // 2
segment = data[start_idx:start_idx + N]

# Примени брза фуриева трансформација
fft_vals = np.fft.rfft(segment)              # комплексни вредности во фреквенциски домен
fft_freqs = np.fft.rfftfreq(N, d=1.0 / rate) # фреквенциска оска

fft_magnitude = np.abs(fft_vals)

# Цртање
plt.figure(figsize=(12, 6))

t = np.arange(N) / rate
plt.subplot(2, 1, 1)
plt.plot(t, segment)
plt.title("Сегмент од временски домен (од средината на аудиото)")
plt.xlabel("Време (секунди)")
plt.ylabel("Амплитуда")

# Амплитудно-фреквенциски спектар
plt.subplot(2, 1, 2)
plt.plot(fft_freqs, fft_magnitude)
plt.title("Фреквенциски домен (FFT)")
plt.xlabel("Фреквенција (Hz)")
plt.ylabel("Велилина")
plt.xlim(0, 1000)  # Зумирање

plt.tight_layout()
plt.show()
