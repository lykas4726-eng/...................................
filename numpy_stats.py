import numpy as np


def numpy_stats(numbers):
    arr = np.array(numbers)
    return {
        "середнє": float(np.mean(arr)),
        "медіана": float(np.median(arr)),
        "відхилення": round(float(np.std(arr)), 2),
    }
