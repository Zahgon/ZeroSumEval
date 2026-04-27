# Copyright (c) Meta Platforms, Inc. and affiliates.

from zero_sum_eval.core.registry import METRIC_REGISTRY

@METRIC_REGISTRY.register()
def exact_match(pred: str, gt: str):
    pass

@METRIC_REGISTRY.register()
def exact_match_lower(pred: str, gt: str):
    pass
