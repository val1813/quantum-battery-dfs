"""Noise models: collective dephasing, partial collectivity, Lindblad evolution."""
import numpy as np


def collective_dephase(rho: np.ndarray, t: float, m_vals: np.ndarray,
                       gamma: float) -> np.ndarray:
    """Apply collective dephasing for time t.

    Under L = sqrt(gamma) * sum_i sigma_z^(i), coherence rho_ij decays as
    exp(-(m_i - m_j)^2 * gamma * t / 2).

    Args:
        rho: density matrix
        t: evolution time
        m_vals: array of magnetization quantum numbers for each basis state
        gamma: dephasing strength
    """
    r = rho.copy()
    n = len(m_vals)
    for i in range(n):
        for j in range(i + 1, n):
            rate = (m_vals[i] - m_vals[j])**2 * gamma / 2
            decay = np.exp(-rate * t)
            r[i, j] *= decay
            r[j, i] = r[i, j].conj()
    return r


def partial_collective_dephase_2qubit(rho: np.ndarray, t: float, f: float,
                                       gamma: float) -> np.ndarray:
    """Apply partial collective dephasing to a 2-qubit system.

    Model: fraction f of noise is collective, (1-f) is independent.
    Basis: |00>, |01>, |10>, |11>.

    Args:
        rho: 4x4 density matrix
        t: evolution time
        f: collectivity fraction (0=independent, 1=collective)
        gamma: total dephasing strength
    """
    sz_A = np.array([1, 1, -1, -1])
    sz_B = np.array([1, -1, 1, -1])
    m_coll = sz_A + sz_B  # [2, 0, 0, -2]

    r = rho.copy()
    for i in range(4):
        for j in range(i + 1, 4):
            rate_coll = f * gamma * (m_coll[i] - m_coll[j])**2 / 2
            rate_A = (1 - f) * gamma * (sz_A[i] - sz_A[j])**2 / 2
            rate_B = (1 - f) * gamma * (sz_B[i] - sz_B[j])**2 / 2
            total_rate = rate_coll + rate_A + rate_B
            r[i, j] *= np.exp(-total_rate * t)
            r[j, i] = r[i, j].conj()
    return r


def magnetization_values(N: int) -> np.ndarray:
    """Compute magnetization m = N - 2*hamming_weight for each basis state."""
    return np.array([N - 2 * bin(k).count('1') for k in range(2**N)])
