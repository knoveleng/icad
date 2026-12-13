"""Download Time-RCD's multivariate checkpoint and write a copy TSB-AD's port can load.

The published file names one parameter per layer `...binary_attention_bias.emd.weight`; TSB-AD's model code calls
the same (2, n_heads) embedding `...binary_attention_bias.embedding.weight`, so its strict load fails for every
multivariate series. This script renames those keys and changes nothing else.

  .venv/bin/python scripts/fetch_time_rcd_multi.py     # -> data/sources/time_rcd/pretrain_checkpoint_best_multi.pth
"""
import sys
from pathlib import Path

import torch
from huggingface_hub import hf_hub_download

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "third_party" / "TSB-AD"))
from TSB_AD.models import Time_RCD  # noqa: E402

source = hf_hub_download(repo_id=Time_RCD.HF_REPO_ID, filename=Time_RCD.MULTI_CHECKPOINT)
state = torch.load(source, map_location="cpu")["model_state_dict"]
renamed = {k.replace("binary_attention_bias.emd.", "binary_attention_bias.embedding."): v for k, v in state.items()}
out = ROOT / "data" / "sources" / "time_rcd" / "pretrain_checkpoint_best_multi.pth"
out.parent.mkdir(parents=True, exist_ok=True)
torch.save({"model_state_dict": renamed}, out)
print(f"{out}: {len(renamed)} tensors, {sum(k != r for k, r in zip(state, renamed))} renamed")
