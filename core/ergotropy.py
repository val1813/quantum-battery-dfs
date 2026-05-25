"""Ergotropy and quantum work advantage calculations."""
import numpy as np


def ergotropy(rho: np.ndarray, H_diag: np.ndarray) -> float:
    """Compute ergotropy of state rho under Hamiltonian with eigenvalues H_diag.

    Ergotropy = Tr[rho H] - Tr[pi(rho) H], where pi(rho) is the passive state
    obtained by sorting eigenvalues of rho in descending order aligned with
    ascending energy eigenvalues.
    """
    eigenvalues_rho = np.sort(np.linalg.eigvalsh(rho))[::-1]  # descending
    eigenvalues_H = np.sort(H_diag)  # ascending
    E_actual = np.real(np.trace(rho @ np.diag(H_diag)))
    E_passive = np.sum(eigenvalues_rho * eigenvalues_H)
    return max(0.0, E_actual - E_passive)


def quantum_work_advantage(rho: np.ndarray, H_diag: np.ndarray) -> float:
    """Compute quantum work advantage DW = erg(rho) - erg(rho_dephased).

    The dephased state rho_d retains only diagonal elements in the energy basis.
    DW quantifies work extractable solely due to quantum coherence.
    """
    rho_dephased = np.diag(np.diag(rho).real).astype(complex)
    return ergotropy(rho, H_diag) - ergotropy(rho_dephased, H_diag)
