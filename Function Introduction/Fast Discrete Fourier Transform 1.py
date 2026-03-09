import numpy as np
from scipy.io import wavfile
import matplotlib.pyplot as plt

# Фуриевата трансформација го менува доменот на дадена функција од временски во фреквенциски.
# Во Python има веќе постоечки методи за примена на Фуриевата трансформација и алгоритми / фунцкии слични на неа
# во библиотеката numpy. Даден е следниот пример:

# Креираме едноставен синусоиден бран со фреквенција 5 Hz
rate = 50        # број на примероци во секунда
T = 2.0          # вкупно времетраење на аудиото
t = np.linspace(0, T, int(rate*T), endpoint=False) # креираме низа почнувајќи од 0 и завршувајќи со Т со rate * T точки
freq = 5         # 5 hz
signal = np.sin(2*np.pi*freq*t)

# Применуваме брза фуриева трансформација
N = len(signal)
fft_vals = np.fft.rfft(signal)
fft_freqs = np.fft.rfftfreq(N, d=1.0/rate)

# Кога се применува апсолутна вредност на комплексна вредност, всушност се пресметува магнитуда на таа вредност по формулата:
# magnitude = sqrt(real^2 + im^2)
# Магнитудата потоа се скалира (објаснето во документацијата)
fft_magnitude = (2.0 / N) * np.abs(fft_vals)

# Печатење на првите 10 фреквенции и нивни амплитуди
print("Фреквенции (Hz):", fft_freqs[:11])
print("Величини:", np.round(fft_magnitude[:11], 3))

# Цртање
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

# Временски домен
ax1.plot(t, signal)
ax1.set_title("Временски домен (5 Hz синус)")
ax1.set_xlabel("Време (секунди)")
ax1.set_ylabel("Амплитуда")

# Фреквенциски домен
ax2.stem(fft_freqs, fft_magnitude)
ax2.set_xlim(0, 20)
ax2.set_title("Фреквенциски домен (со rfft)")
ax2.set_xlabel("Фреквенција (Hz)")
ax2.set_ylabel("Величина")

plt.tight_layout()
plt.show()