import numpy as np
import awkward as ak
import uproot
from Src.config import RAW_FILE, PROCESSED_FILE, TREE_PATH, LUMI_PATH, COLUMNS


def get_luminosity(file_path=RAW_FILE) -> tuple[float, float]:
    with uproot.open(file_path) as f:
        lumi_tree = f[LUMI_PATH]
        lumi = np.sum(lumi_tree["IntegratedLuminosity"].array(library="np"))
        lumi_err = np.sqrt(np.sum(lumi_tree["IntegratedLuminosityErr"].array(library="np") ** 2))
    return float(lumi), float(lumi_err)


def extract_and_filter(file_path=RAW_FILE, out_path=PROCESSED_FILE) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with uproot.open(file_path) as f:
        tree = f[TREE_PATH]
        print(f"Total entries in {TREE_PATH}: {tree.num_entries}")

        available = [c for c in COLUMNS if c in tree.keys()]
        missing = [c for c in COLUMNS if c not in tree.keys()]
        if missing:
            print(f"Skipping missing branches: {missing}")

        events = tree.arrays(available, library="ak")

    mask = (
        (events["B0_DIRA_OWNPV"] > 0.999)
        & (events["B0_IPCHI2_OWNPV"] < 25)
        & (events["B0_ENDVERTEX_CHI2"] / events["B0_ENDVERTEX_NDOF"] < 10)
        & (events["Kplus_ProbNNk"] > 0.2)
        & (events["Kplus_ProbNNghost"] < 0.3)
    )
    filtered = events[mask]
    print(f"Entries after basic cuts: {len(filtered)} ({100 * len(filtered) / len(events):.1f}%)")

    df = ak.to_dataframe(filtered)
    df.to_parquet(out_path, index=False)
    print(f"Saved cleaned dataset to {out_path}")


if __name__ == "__main__":
    lumi, err = get_luminosity()
    print(f"Integrated Luminosity: {lumi:.4f} ± {err:.4f}")
    extract_and_filter()
