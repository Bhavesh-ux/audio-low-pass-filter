import numpy as np
from scipy.io import wavfile
from scipy import signal
import matplotlib.pyplot as plt
import os

# ===== Check current folder =====
print("Current Folder:", os.getcwd())
print("Files in this folder:", os.listdir())

# ===== File Name (change only this if needed) =====
file_path = "test.wav"

# ===== Check file exists =====
if not os.path.exists(file_path):
    print("Error: File not found!")
    exit()

# ===== Read WAV File =====
sample_rate, data = wavfile.read(file_path)
print("Sample Rate:", sample_rate)

# ===== Convert Stereo to Mono =====
if len(data.shape) > 1:
    data = data[:, 0]

# ===== Convert to float =====
data = data.astype(np.float32)

# ===== Low Pass Filter =====
cutoff = 2000
nyquist = 0.5 * sample_rate
normal_cutoff = cutoff / nyquist

b, a = signal.butter(6, normal_cutoff, btype='low')
filtered_data = signal.filtfilt(b, a, data)

# ===== Normalize =====
filtered_data = filtered_data / np.max(np.abs(filtered_data))

# ===== Convert back to int16 =====
filtered_data = np.int16(filtered_data * 32767)

# ===== Save Output =====
wavfile.write("output.wav", sample_rate, filtered_data)

print("Filtering Completed! Output saved as output.wav")

# ===== Plot Graph =====
plt.figure()
plt.plot(data[:1000], label="Original")
plt.plot(filtered_data[:1000], label="Filtered")
plt.legend()
plt.title("Signal Comparison")
plt.xlabel("Samples")
plt.ylabel("Amplitude")

# ===== plot Graph save =======
plt.savefig("graph.png")
print("Graph saved in graph.png")
