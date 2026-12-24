import pandas as pd
import matplotlib.pyplot as plt
import mplhep as hep
from Src.config import PROCESSED_FILE, FIGURES_DIR

hep.style.use("LHCb2")


def plot_mass_peaks() -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_parquet(PROCESSED_FILE)

    targets = [
        ("B0_M", r"$B^0$ Candidate Mass", "b0_mass.png", (5000, 5600)),
        ("D_0_M", r"$D^0$ Candidate Mass", "d0_mass.png", (1800, 1930)),
        ("KS0_M", r"$K_S^0$ Candidate Mass", "ks0_mass.png", (460, 540)),
    ]

    for col, title, filename, (xmin, xmax) in targets:
        if col not in df.columns:
            print(f"Column {col} not found, skipping.")
            continue
        vals = df[col].dropna()
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.hist(vals, bins=100, range=(xmin, xmax), histtype="stepfilled", alpha=0.75)
        ax.set_title(title)
        ax.set_xlabel(f"{col} [MeV/$c^2$]")
        ax.set_ylabel("Candidates")
        out = FIGURES_DIR / filename
        fig.savefig(out, dpi=150, bbox_inches="tight")
        plt.close(fig)
        print(f"Saved {out}")


if __name__ == "__main__":
    plot_mass_peaks()
