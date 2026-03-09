import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from scipy.signal import find_peaks

# Параметри на кодот
FILENAME = "GuitarChord-EbMinor7.wav"
MAX_PLOT_FREQ = 1000  # Hz, максимална вредност за х оска (фреквенција)
PEAK_THRESHOLD = 0.35  # во однос на максималната амплитуда

# Помошна функција која конвертира од фреквенција во Hz во музичка нота. Не е од суштинска важност за проектот.
NOTE_NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F',
              'F#', 'G', 'G#', 'A', 'A#', 'B']

def freq_to_note_name(freq):
    if freq <= 0:
        return None
    # MIDI (A4 = 440Hz = MIDI 69)
    midi_num = int(round(69 + 12*np.log2(freq/440.0)))
    note_name = NOTE_NAMES[midi_num % 12]
    octave = midi_num // 12 - 1
    return f"{note_name}{octave}"

# Читај WAV
rate, data = wavfile.read(FILENAME)
if data.ndim > 1:
    data = data[:, 0]
data = data.astype(np.float32)
data /= np.max(np.abs(data))  # Нормализираме за сите вредности да ни паднат во интервалот [-1.0, 1.0].

N = len(data)
t = np.arange(N) / rate # Низа со временски индекси за секој примерок

# Брза Фуриева Трансформација
fft_vals = np.fft.rfft(data)
fft_freqs = np.fft.rfftfreq(N, d=1.0 / rate)
print(fft_freqs)
print(fft_vals)

fft_magnitude = (2.0 / N) * np.abs(fft_vals)
fft_magnitude[0] /= 2.0
print(fft_magnitude)

# Добиваме график со бројни „ридови“, од кои 4те највисоки се 4те најважни ноти во самиот акорд: примата, терцата, квинтата и септимата (молска).
peak_indices, _ = find_peaks(
    fft_magnitude,
    height=np.max(fft_magnitude) * PEAK_THRESHOLD,
    distance=20
)

peak_freqs = fft_freqs[peak_indices]
peak_amps = fft_magnitude[peak_indices]

# Цртање
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# Временски домен
ax1.plot(t, data, linewidth=0.8)
ax1.set_xlabel("Време (секунди)")
ax1.set_ylabel("Нормализирана амплитуда")
ax1.set_title("Временски домен (бран)")
ax1.set_xlim(0, t[-1])

# Фреквенциски домен
ax2.plot(fft_freqs, fft_magnitude, linewidth=0.8)
ax2.set_xlim(0, MAX_PLOT_FREQ)
ax2.set_xlabel("Фреквенција (Hz)")
ax2.set_ylabel("Амплитуда (еднострана)")
ax2.set_title("Фреквенциски домен (спектар)")

# Означи значајни ридови
for f, a in zip(peak_freqs, peak_amps):
    note = freq_to_note_name(f)
    ax2.axvline(f, color='red', linestyle='--', alpha=0.5)
    ax2.text(f, a, f" {note}\n{f:.1f} Hz",
             rotation=90, va='bottom', ha='left', color='red', fontsize=8)

plt.tight_layout()
plt.show()

# Печати детектирани ноти
print("Детектирани ноти:")
for f in peak_freqs:
    print(f"{f:.1f} Hz -> {freq_to_note_name(f)}")
