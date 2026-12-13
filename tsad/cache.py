"""Content-addressed caches for the two expensive stages.

scores:  cache/scores/<k[:2]>/<k>.npz    one detector on one series (the detector run: CPU or GPU time)
metrics: cache/metrics/<k[:2]>/<k>.json  TSB-AD metrics for one cached score

A key hashes exactly the inputs that affect the output. A series enters as the hash of its file content, never
its path. An entry existing IS the record that the work was done; there is no status file.
"""
import hashlib
import json
import os
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "cache"


def key(stage: str, **inputs) -> str:
    payload = json.dumps({"stage": stage, **inputs}, sort_keys=True, default=str)
    return hashlib.sha256(payload.encode()).hexdigest()[:20]


def content_digest(path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()[:20]


def _path(stage: str, k: str, ext: str) -> Path:
    return CACHE / stage / k[:2] / f"{k}.{ext}"


def has_score(k: str) -> bool:
    return _path("scores", k, "npz").exists()


def save_score(k: str, score: np.ndarray, info: dict) -> None:
    p = _path("scores", k, "npz")
    p.parent.mkdir(parents=True, exist_ok=True)
    # per-process temp name: series with identical content share a key and may be written concurrently
    tmp = p.with_name(f"{k}.{os.getpid()}.tmp.npz")
    np.savez_compressed(tmp, score=score, info=json.dumps(info, default=str))
    tmp.replace(p)


def load_score(k: str):
    with np.load(_path("scores", k, "npz")) as z:
        return z["score"], json.loads(str(z["info"]))


def has_metrics(k: str) -> bool:
    return _path("metrics", k, "json").exists()


def save_metrics(k: str, payload: dict) -> None:
    p = _path("metrics", k, "json")
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(f"{k}.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(payload, default=float))
    tmp.replace(p)


def load_metrics(k: str) -> dict:
    return json.loads(_path("metrics", k, "json").read_text())
