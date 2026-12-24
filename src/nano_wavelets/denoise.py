"""Denoising the normalised signal"""

import numpy as np
import pywt

# Using stationary wavelet transform
def denoise(x, wavelet="haar", level=5, mode="soft", scale=1.0):
    x = np.asarray(x, dtype=float)
    n = len(x)

    # Reflect both ends, to a total length divisible by 2**level
    block = 2**level
    total = int(np.ceil((n + 2*block) / block) * block) 
    left = (total - n ) // 2 # amount of padding left gets 
    right = total - n - left # amount of padding right gets
    # pad with symmetric gives mirror image on either side
    xp = np.pad(x, (left, right), mode="symmetric")

    # One scaling + many detail coefficients totalling length of xp, for every level

    coeffs = pywt.swt(xp, wavelet, level=level, trim_approx=True, norm=True)

    # Thresholding
    lam = scale * np.sqrt ( 2 * np.log(n)) # universal threshold, but this isn't quite right for non-decimated wavelet transform

    out = [coeffs[0]]
    sigma = np.median(np.abs(coeffs[-1]))/0.6745
    for d in coeffs[1:]:
        # d is a array of coefficients
        out.append(pywt.threshold(d, lam * sigma, mode=mode))
    
    return pywt.iswt(out, wavelet, norm=True)[left:left+n]


