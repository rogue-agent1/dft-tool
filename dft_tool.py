#!/usr/bin/env python3
"""dft_tool - Discrete Fourier Transform with magnitude/phase analysis."""
import sys, json, math

def dft(x):
    N = len(x)
    X = []
    for k in range(N):
        real = sum(x[n] * math.cos(2*math.pi*k*n/N) for n in range(N))
        imag = -sum(x[n] * math.sin(2*math.pi*k*n/N) for n in range(N))
        X.append((real, imag))
    return X

def idft(X):
    N = len(X)
    x = []
    for n in range(N):
        val = sum(X[k][0]*math.cos(2*math.pi*k*n/N) - X[k][1]*math.sin(2*math.pi*k*n/N) for k in range(N)) / N
        x.append(val)
    return x

def magnitude(X):
    return [math.sqrt(r**2 + i**2) for r, i in X]

def phase(X):
    return [math.atan2(i, r) for r, i in X]

def power_spectrum(X):
    return [r**2 + i**2 for r, i in X]

def main():
    N = 16; fs = 16
    signal = [math.sin(2*math.pi*3*n/fs) + 0.5*math.sin(2*math.pi*5*n/fs) for n in range(N)]
    print("DFT analysis demo\n")
    X = dft(signal)
    mags = magnitude(X)
    print("Frequency bins (magnitude):")
    for k in range(N//2 + 1):
        freq = k * fs / N
        bar = "█" * int(mags[k] * 2)
        print(f"  {freq:5.1f} Hz: {mags[k]:6.2f} {bar}")
    reconstructed = idft(X)
    error = sum((a-b)**2 for a,b in zip(signal, reconstructed))
    print(f"\nReconstruction MSE: {error:.2e}")
    ps = power_spectrum(X)
    dominant = max(range(N//2), key=lambda k: ps[k] if k > 0 else 0)
    print(f"Dominant frequency: {dominant * fs / N:.1f} Hz")

if __name__ == "__main__":
    main()
