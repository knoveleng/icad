"""The interface every detector implements, and discovery of implementations from a directory.

A detector maps one series to one anomaly score per time point (higher = more anomalous). Comparisons live in
tsad/baselines; our own models will live in tsad/detectors. Adding one is one new file exposing DETECTOR.
"""
import importlib
import pkgutil
from abc import ABC, abstractmethod
from pathlib import Path

import numpy as np

COMPONENT_DIRS = [("tsad.baselines", Path(__file__).parent / "baselines"),
                  ("tsad.detectors", Path(__file__).parent / "detectors")]


class Detector(ABC):
    PARAM_SCHEMA: dict[str, type] = {}
    # Parameters added after results were cached: name -> default. An entry may leave them out, and a detector's
    # resolve() should drop a value equal to the default so that existing cache keys stay valid.
    OPTIONAL: dict = {}

    def resolve(self, params: dict, track: str, config: dict) -> dict:
        """The full parameters that determine the output; these enter the cache key. Override when a parameter
        stands for values defined elsewhere (e.g. a library's default hyperparameters)."""
        return params

    @abstractmethod
    def score(self, data: np.ndarray, train_len: int, params: dict) -> np.ndarray:
        """data: (T, C) float array. train_len: length of the series' anomaly-free prefix (0 if none given).
        params: the dict returned by resolve(). Returns (T,) scores."""


def discover() -> dict[str, type[Detector]]:
    found = {}
    for package_name, package_path in COMPONENT_DIRS:
        for _, mod_name, _ in pkgutil.iter_modules([str(package_path)]):
            cls = getattr(importlib.import_module(f"{package_name}.{mod_name}"), "DETECTOR", None)
            if cls is not None:
                found[mod_name] = cls
    return found


def build(config: dict, detector_id: str, track: str):
    """Validate a `detectors.<id>` entry against its PARAM_SCHEMA and return (instance, resolved params)."""
    if detector_id not in config["detectors"]:
        raise ValueError(f"detector '{detector_id}' is not in config `detectors`: {sorted(config['detectors'])}")
    entry = config["detectors"][detector_id]
    classes = discover()
    if entry["name"] not in classes:
        raise ValueError(f"detector module '{entry['name']}' not found; available: {sorted(classes)}")
    cls, given = classes[entry["name"]], entry.get("params", {})
    missing = cls.PARAM_SCHEMA.keys() - given.keys() - cls.OPTIONAL.keys()
    extra = given.keys() - cls.PARAM_SCHEMA.keys()
    if missing or extra:
        raise ValueError(f"detectors.{detector_id}.params: missing={missing}, extra={extra}; "
                         f"schema={cls.PARAM_SCHEMA}")
    for name, typ in cls.PARAM_SCHEMA.items():
        if name in given and not isinstance(given[name], typ):
            raise ValueError(f"detectors.{detector_id}.params.{name}: expected {typ.__name__}, got {given[name]!r}")
    instance = cls()
    return instance, instance.resolve(given, track, config)
