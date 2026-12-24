An end-to-end physics data pipeline built with LHCb Open Data (`00402314_00000001_1.dvntuple.root`). It ingests raw CERN `.root` collision files using `uproot` and `awkward`, checks integrated luminosity, applies quality and particle-identification (PID) selection cuts to isolate $B^0 \to D^0 K_S^0 \pi$ candidates, exports a cleaned Parquet dataset, and generates invariant mass plots with `mplhep`.

## Disclaimer

This is an independent, educational data engineering project built using publicly available LHCb Open Data. It is not affiliated with, endorsed by, or officially reviewed by CERN or the LHCb Collaboration.

## Project Structure

```text
Lhcb_dkspi_pipeline/
├── Data/
│   ├── 00402314_00000001_1.dvntuple.root   # Raw LHCb Open Data (not committed)
│   └── dkspi_selected.parquet              # Cleaned output dataset (not committed)
├── Notebooks/
│   ├── 01_inspect_data.ipynb               # Branch exploration & luminosity check
│   └── 02_analysis_plots.ipynb             # Interactive mass plots & correlations
├── Outputs/
│   ├── b0_mass.png                         # B0 candidate mass distribution
│   ├── d0_mass.png                         # D0 candidate mass distribution
│   └── ks0_mass.png                        # KS0 candidate mass distribution
├── Src/
│   ├── __init__.py
│   ├── config.py                           # Paths, tree names, and selected branches
│   ├── extract.py                          # ROOT ingestion, filtering, Parquet export
│   └── plots.py                            # LHCb2-styled histogram generation
├── .gitignore
├── requirements.txt
└── README.md
```

## Quick Start

### 1. Clone the repository

```bash
git clone [https://github.com/NusretEhmedov/lhcb-dkspi-pipeline.git](https://github.com/NusretEhmedov/lhcb-dkspi-pipeline.git)
cd lhcb-dkspi-pipeline
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add the raw data

Place `00402314_00000001_1.dvntuple.root` from the LHCb Open Data portal inside the `Data/` directory.

### 4. Run the pipeline

Run both modules from the project root:

```bash
python -m Src.extract
python -m Src.plots
```

* `Src.extract` reads `GetIntegratedLuminosity/LumiTuple` and `DKSpi/DecayTree`, prints the integrated luminosity and entry counts before/after selection cuts, and writes `Data/dkspi_selected.parquet`.
* `Src.plots` loads the Parquet file and saves the invariant mass histograms to `Outputs/`.

## Pipeline Details

### Selection Cuts (`Src/extract.py`)

Candidates are filtered using starter vertex-quality and kaon-PID criteria:

* `B0_DIRA_OWNPV > 0.999`
* `B0_IPCHI2_OWNPV < 25`
* `B0_ENDVERTEX_CHI2 / B0_ENDVERTEX_NDOF < 10`
* `Kplus_ProbNNk > 0.2`
* `Kplus_ProbNNghost < 0.3`

### Output Mass Distributions

| Particle | Branch | Plot Range ($\text{MeV}/c^2$) | Output File |
| :--- | :--- | :--- | :--- |
| $B^0$ | `B0_M` | $5000 - 5600$ | `Outputs/b0_mass.png` |
| $D^0$ | `D_0_M` | $1800 - 1930$ | `Outputs/d0_mass.png` |
| $K_S^0$ | `KS0_M` | $460 - 540$ | `Outputs/ks0_mass.png` |

## Tech Stack

* **HEP I/O & Array Processing:** `uproot`, `awkward`
* **Data Handling & Storage:** `numpy`, `pandas`, `pyarrow` (Parquet)
* **Visualization:** `matplotlib`, `mplhep` (`LHCb2` style)
* **Exploration:** Jupyter Notebooks

