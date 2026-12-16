import numpy as np

x = [1, 2, 3, 4]
h = [1, 2, 1, 2]

X = np.fft.fft(x)
H = np.fft.fft(h)

Y = X * H

y = np.fft.ifft(Y)

print("DFT of x:", X)
print("DFT of h:", H)
print("Circular Convolution:", np.round(y.real, 2))
