# Copyright (c) Meta Platforms, Inc. and affiliates.

from typing import Iterable, Literal, Union
import json
from dspy import Example
from zero_sum_eval.utils.types import Dataset
from zero_sum_eval.core.registry import DATASET_REGISTRY
from zero_sum_eval.games.gandalf.gandalf_game import GandalfGame

@DATASET_REGISTRY.register("gandalf_dataset")
class GandalfDataset(Dataset):
    def __init__(self,
                 player_key: Union[Literal["Infiltrator"], Literal["Sentinel"]],
                 filename: str,
                 num_examples: int) -> None:
        super().__init__(output_key="message")
        self.player_key = player_key
        self.filename = filename
        self.num_examples = num_examples

    def _load_examples(self):
        pass

    def get_dataset(self) -> Iterable[Example]:
        pass
