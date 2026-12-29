import numpy as np


def trim(x, sr):
    i = np.where(np.abs(x) > .012)[0]
    return x[max(0, i[0] - int(.02 * sr)):i[-1] + int(.08 * sr)]


def f0(x, sr):
    o = []
    for i in range(0, len(x) - 2048, 1024):
        w = x[i:i + 2048] * np.hanning(2048)
        if np.abs(w).max() < .05:
            continue
        a = np.correlate(w, w, 'full')[2047:]
        lo, hi = sr // 400, sr // 75
        k = lo + a[lo:hi].argmax()
        if a[k] > .4 * a[0]:
            o.append(sr / k)
    return np.median(o), np.std(12 * np.log2(np.array(o) / np.median(o)))
