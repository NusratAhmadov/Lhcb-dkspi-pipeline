from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Matches your exact folder layout
RAW_FILE = BASE_DIR / "Data" / "00402314_00000001_1.dvntuple.root"
PROCESSED_FILE = BASE_DIR / "Data" / "dkspi_selected.parquet"
FIGURES_DIR = BASE_DIR / "Outputs"

TREE_PATH = "DKSpi/DecayTree"
LUMI_PATH = "GetIntegratedLuminosity/LumiTuple"

COLUMNS = [
    "runNumber", "eventNumber", "Polarity",
    "B0_M", "B0_MM", "B0_P", "B0_PT",
    "B0_ENDVERTEX_CHI2", "B0_ENDVERTEX_NDOF",
    "B0_DIRA_OWNPV", "B0_IPCHI2_OWNPV", "B0_FDCHI2_OWNPV",
    "D_0_M", "D_0_PT", "KS0_M", "KS0_PT",
    "Kplus_ProbNNk", "Kplus_ProbNNghost",
    "Kplus_0_ProbNNk", "Kplus_0_ProbNNghost",
    "piminus_ProbNNpi", "piplus_ProbNNpi",
    "piminus_0_ProbNNpi", "piminus_1_ProbNNpi",
]
