import numpy as np
import math

def compute_norm(arr: np.ndarray, norm_type: str) -> float:
    """
    Compute the specified norm of the input array.

    'l1', 'l2' and 'linf' are entrywise norms and accept a 1D or 2D array.
    'frobenius' is a matrix norm and must raise a ValueError if arr is not 2D.

    Args:
        arr: Input numpy array (1D or 2D)
        norm_type: Type of norm ('l1', 'l2', 'linf', or 'frobenius')

    Returns:
        The computed norm as a float
    """
    # Your code here
    if arr.ndim not in (1, 2):
        raise ValueError("Input array must be 1D or 2D.")

    if norm_type == "l1":
        return float(sum(abs(x) for x in arr.flat))

    elif norm_type == "l2":
        return float(math.sqrt(sum(abs(x) ** 2 for x in arr.flat)))

    elif norm_type == "linf":
        return float(max(abs(x) for x in arr.flat))

    elif norm_type == "frobenius":
        if arr.ndim != 2:
            raise ValueError("Frobenius norm requires a 2D array.")
        total = 0.0
        for i in range(arr.shape[0]):
            for j in range(arr.shape[1]):
                total += abs(arr[i, j]) ** 2
        return float(math.sqrt(total))

    else:
        raise ValueError(f"Unsupported norm_type: {norm_type}")