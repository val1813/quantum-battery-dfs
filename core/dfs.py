"""DFS structure: m=0 sector enumeration and state construction."""
import numpy as np
from math import comb


def dfs_indices(N: int, m_target: int = 0) -> list:
    """Return computational-basis indices in the m=m_target sector.

    For N qubits, m = N - 2*hamming_weight(k).
    Default m_target=0 gives the largest DFS sector for even N.
    """
    indices = []
    for k in range(2**N):
        hw = bin(k).count('1')
        m = N - 2 * hw
        if m == m_target:
            indices.append(k)
    return indices


def dfs_dimension(N: int) -> int:
    """Dimension of the m=0 DFS sector = C(N, N//2)."""
    return comb(N, N // 2)


def dfs_equal_superposition(N: int, m_target: int = 0) -> np.ndarray:
    """Construct the equal-weight superposition state in the DFS sector.

    Returns the full 2^N x 2^N density matrix.
    """
    dim = 2**N
    idx = dfs_indices(N, m_target)
    d = len(idx)
    rho = np.zeros((dim, dim), dtype=complex)
    for i in idx:
        for j in idx:
            rho[i, j] = 1.0 / d
    return rho


def energy_spectrum(N: int, omega: float = 0.5) -> np.ndarray:
    """Energy eigenvalues for N qubits: E_k = omega * hamming_weight(k)."""
    return np.array([omega * bin(k).count('1') for k in range(2**N)])
