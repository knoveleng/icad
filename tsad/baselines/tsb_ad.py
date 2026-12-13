"""Any detector implemented in the TSB-AD library (classical methods, trained-per-series deep models and its
wrappers for released foundation models), run exactly as TSB-AD's benchmark scripts run it.

params.model is a TSB-AD model name (e.g. Sub_PCA, TSPulse_ZS, Time_RCD); params.hp overrides entries of TSB-AD's
published optimal hyperparameters for the track. The merged hyperparameters and the pinned TSB-AD commit enter
the cache key.
"""
from ..detector import Detector


class TsbAd(Detector):
    PARAM_SCHEMA = {"model": str, "hp": dict}

    def resolve(self, params, track, config):
        from TSB_AD.HP_list import Optimal_Multi_algo_HP_dict, Optimal_Uni_algo_HP_dict
        univariate = config["resources"]["tracks"].get(track, {}).get("univariate", track == "U")
        optimal = (Optimal_Uni_algo_HP_dict if univariate else Optimal_Multi_algo_HP_dict).get(params["model"], {})
        if not optimal and not params["hp"]:
            raise ValueError(f"TSB-AD publishes no hyperparameters for {params['model']!r} on track {track}; "
                             f"give them in params.hp")
        return {"model": params["model"], "hp": {**optimal, **params["hp"]},
                "tsb_ad_commit": config["resources"]["tsb_ad"]["commit"]}

    def score(self, data, train_len, params):
        from TSB_AD import model_wrapper
        name = params["model"]
        run = getattr(model_wrapper, f"run_{name}")  # called directly: TSB-AD's dispatcher swallows exceptions
        if name in model_wrapper.Semisupervise_AD_Pool:
            return run(data[:train_len], data, **params["hp"])
        if name in model_wrapper.Unsupervise_AD_Pool:
            return run(data, **params["hp"])
        raise ValueError(f"{name!r} is in neither TSB-AD detector pool")


DETECTOR = TsbAd
