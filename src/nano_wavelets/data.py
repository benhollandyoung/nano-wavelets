"""Import data into Python classes"""
from pathlib import Path
from typing import NamedTuple

import numpy as np
import pod5

class Signal(NamedTuple):
    read_id: str
    signal: np.ndarray
    sample_rate: int


def read_signals(path: str | Path):
    """Give (read_id, signal in picoamps (current), sample_rate) in a Signal named tuple for each read in the POD5 file."""

    with pod5.Reader(path) as reader:
        for read in reader.reads():
            yield Signal(str(read.read_id), read.signal_pa.astype(np.float32), read.run_info.sample_rate)
