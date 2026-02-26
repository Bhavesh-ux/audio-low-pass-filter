import numpy as np
from scipy.io import wavfile

fs = 44100
t = np.linspace(0,1,fs)
signal = 0.5*np.sin(2*np.pi*440*t)
wavfile.write("test.wav",fs,signal.astype(np.float23))
