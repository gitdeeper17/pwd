"""Generate placeholder figures for pwd (N=4, v0.6).

Figures 01, 02: from N=4 run (placeholder — N=16 later).
Figures 03, 04, 05: static (orderings, Hamiltonian terms, protocol).
"""

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from pwd_walks.palindromic_helium import HeliumWalk, ORDERINGS


OUT = Path("paper/v0.1/figures")
OUT.mkdir(parents=True, exist_ok=True)

N = 4
A = 0.5
DT = 0.05
STEPS = 200


def figure_01():
    """Radial density rho(r) for 6 orderings (N=4, T=10, strang)."""
    fig, ax = plt.subplots(figsize=(10, 6))
    w = HeliumWalk(N=N, a=A, dt=DT)
    C = w.c

    colors = {
        "P1": "tab:blue", "P2": "tab:green", "P3": "tab:olive",
        "N1": "tab:red", "N2": "tab:orange", "N3": "tab:purple",
    }

    for name in ["P1", "P2", "P3", "N1", "N2", "N3"]:
        psi, _ = w.run_itp(ORDERINGS[name], steps=STEPS, dt=DT, Zeff=2.0, method="strang")
        dens = np.sum(np.abs(psi) ** 2, axis=(0, 1))
        rho1 = dens.sum(axis=(3, 4, 5))
        X, Y, Z = np.meshgrid(C, C, C, indexing="ij")
        R = np.sqrt(X ** 2 + Y ** 2 + Z ** 2)
        r_vals = R.flatten()
        rho_vals = rho1.flatten()

        bins = np.linspace(0, r_vals.max() * 1.05, 12)
        idx = np.digitize(r_vals, bins) - 1
        rho_r = np.array([rho_vals[idx == k].mean() if (idx == k).any() else 0
                          for k in range(len(bins) - 1)])
        r_centers = 0.5 * (bins[:-1] + bins[1:])
        ax.plot(r_centers, rho_r + 1e-12, marker="o", color=colors[name], label=name)

    ax.set_yscale("log")
    ax.set_xlabel("r (a.u.)")
    ax.set_ylabel("radial density (log)")
    ax.set_title("Figure 01 — Ground-state density (N=4, T=10)")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT / "Figure_01_GroundStateDensity.png", dpi=150)
    plt.close(fig)
    print("✔ Figure_01")


def figure_02():
    """Single-particle dispersion E(k) — mass gap at k=0."""
    fig, ax = plt.subplots(figsize=(10, 6))
    k = np.linspace(-np.pi / A, np.pi / A, 200)
    m = 1.0
    E_plus = np.sqrt((np.sin(k * A) / A) ** 2 + m ** 2)
    E_minus = -E_plus
    ax.plot(k, E_plus, "tab:blue", label="upper band")
    ax.plot(k, E_minus, "tab:blue", label="lower band")
    ax.axhline(0, color="gray", linestyle="--", alpha=0.5)
    ax.fill_between(k, E_minus, E_plus, where=(E_plus > 0), alpha=0.1, color="tab:blue")
    ax.annotate("mass gap 2m", xy=(0, 0), xytext=(0.3, 1.5),
                arrowprops=dict(arrowstyle="->"), fontsize=10)
    ax.set_xlabel("k (1/a.u.)")
    ax.set_ylabel("E(k) (a.u.)")
    ax.set_title("Figure 02 — Single-particle dispersion (mass gap at k=0)")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT / "Figure_02_Dispersion.png", dpi=150)
    plt.close(fig)
    print("✔ Figure_02")


def figure_03():
    """Schematic: 6 orderings (P1–P3, N1–N3)."""
    fig, ax = plt.subplots(figsize=(12, 6))
    colors = {"X": "tab:blue", "Y": "tab:cyan", "Z": "teal", "T": "tab:orange"}
    for row, (name, ops) in enumerate(ORDERINGS.items()):
        y = -row
        for col, op in enumerate(ops):
            ax.add_patch(plt.Rectangle((col, y), 0.9, 0.8,
                                       facecolor=colors[op], edgecolor="black"))
            ax.text(col + 0.45, y + 0.4, op, ha="center", va="center", fontsize=12, color="white")
        if name.startswith("P"):
            ax.axvline(3.5, ymin=(-row - 0.5) / 6, ymax=(-row + 1) / 6,
                       color="red", linestyle="--", alpha=0.5)
        ax.text(-1, y + 0.4, name, ha="right", va="center", fontsize=12, fontweight="bold")
    ax.set_xlim(-2, 8)
    ax.set_ylim(-5.5, 1.5)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Figure 03 — Six orderings (P1–P3 palindromic, N1–N3 non-palindromic)")
    fig.tight_layout()
    fig.savefig(OUT / "Figure_03_OrderingsDiagram.png", dpi=150)
    plt.close(fig)
    print("✔ Figure_03")


def figure_04():
    """Schematic: 3 terms (T, V_nuc, V_ee)."""
    fig, axes = plt.subplots(1, 3, figsize=(12, 4))
    titles = ["Kinetic", "Nuclear", "Electron-electron"]
    eqs = [r"$T = \sum_i \frac{p_i^2}{2m}$",
           r"$V_{\mathrm{nuc}} = -\frac{Z e^2}{4\pi\varepsilon_0 r_i}$",
           r"$V_{ee} = \frac{e^2}{4\pi\varepsilon_0 |r_1 - r_2|}$"]
    for ax, title, eq in zip(axes, titles, eqs):
        ax.text(0.5, 0.6, title, ha="center", va="center", fontsize=16, fontweight="bold")
        ax.text(0.5, 0.3, eq, ha="center", va="center", fontsize=14)
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis("off")
    fig.suptitle("Figure 04 — Three terms of the helium Hamiltonian")
    fig.tight_layout()
    fig.savefig(OUT / "Figure_04_HamiltonianTerms.png", dpi=150)
    plt.close(fig)
    print("✔ Figure_04")


def figure_05():
    """Schematic: protocol flow."""
    fig, ax = plt.subplots(figsize=(10, 12))
    steps = [
        ("1. Lattice", "N=16, a=0.25\n28 qubits"),
        ("2. Ordering", "P1–P3, N1–N3\n6 orderings"),
        ("3. ITP", "T=2000, dt=0.05\nstrang"),
        ("4. Convergence", "dt, projection\ninitial, grid\n(< 0.5%, 1e-4, 0.5%, 1%)"),
        ("5. Signature", "S1 (gap) ∧\nS2 (bound state)"),
        ("6. Verdict", "F-nec / F-suf\n/ F-none"),
    ]
    for i, (title, sub) in enumerate(steps):
        y = 1 - i * 0.15
        ax.text(0.5, y, title, ha="center", va="center", fontsize=14, fontweight="bold")
        ax.text(0.5, y - 0.05, sub, ha="center", va="center", fontsize=11, color="gray")
        if i < len(steps) - 1:
            ax.annotate("", xy=(0.5, y - 0.12), xytext=(0.5, y - 0.03),
                        arrowprops=dict(arrowstyle="->", lw=2))
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.05, 1.05)
    ax.axis("off")
    ax.set_title("Figure 05 — Frozen numerical protocol (Section 5)")
    fig.tight_layout()
    fig.savefig(OUT / "Figure_05_ProtocolFlow.png", dpi=150)
    plt.close(fig)
    print("✔ Figure_05")


if __name__ == "__main__":
    figure_01()
    figure_02()
    figure_03()
    figure_04()
    figure_05()
    print("✔ All 5 figures generated in", OUT)
