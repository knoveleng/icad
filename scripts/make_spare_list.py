"""Write data/lists/TSB-AD-U-Spare.csv: the curated TSB-AD-U series that are in neither the tuning nor the evaluation list.
A development split with more series than the 48 of the tuning list (UCR, YAHOO, WSD and Stock only)."""
import sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
from tsad import cli
cfg = cli.load_config(overrides=[]); track = cfg["resources"]["tracks"]["U"]
listed = set().union(*(pd.read_csv(ROOT / track["file_lists"][s])["file_name"] for s in ("tuning", "eval")))
spare = sorted(p.name for p in (ROOT / track["data_dir"]).glob("*.csv") if p.name not in listed)
out = ROOT / track["file_lists"]["spare"]; out.parent.mkdir(parents=True, exist_ok=True)
pd.DataFrame({"file_name": spare}).to_csv(out, index=False)
print(f"{len(spare)} series -> {out.relative_to(ROOT)}")
