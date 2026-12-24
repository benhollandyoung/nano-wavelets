"""Run change-point detection/segmentation with ruptures"""

import numpy as np
import ruptures as rpt
from typing import NamedTuple

class Level(NamedTuple):
    start: int
    end: int
    mean: float

# we need a cost function and a search method
# input is the denoised normalised trace current

def segment(x):
    n = len(x)
    # estimate for standard deviation, is this constant? hmm
    # the idea behind this estimate is that diffs remove the means, but leave the mean jumps, but the big outliers in jumps are ignored by the median, sure? but surely jumps are outliers sometimes...
    sigma_hat = np.median(np.abs(np.diff(x))) / (0.6745 *  np.sqrt(2)) # dividing by square root here to get back to Gaussian standard deviation
    # Using Pelt search method, l2 model for modelling mean shifts, min size of segments is 10, jump says which points are allowed to have jumps i..e multiples of jump
    algo = rpt.Pelt(model="l2", min_size=10,jump=1).fit(x)
    # here we use penalty 
    # penalty seemed too small, so made it a bit bigger
    bkps = algo.predict(pen=2 * sigma_hat**2 * np.log(n)*1000)
    #TODO
    # implement some checks for which method is best here
    val = bkps
    val.insert(0,0)
    out = []
    index = 0
    for _ in range(len(val)-1):
        start = val[index]
        end = val[index+1]
        mean = np.mean(x[start:end])
        out.append(Level(start=start,end=end,mean=mean))
        index += 1

    return out


