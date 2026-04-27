# Copyright (c) Meta Platforms, Inc. and affiliates.

from typing import Iterable, Literal, Union
import json
from dspy import Example
from zero_sum_eval.utils.types import Dataset
from zero_sum_eval.core.registry import DATASET_REGISTRY
from zero_sum_eval.games.mathquiz.mathquiz_player import TEACHER_KEY, STUDENT_KEY

@DATASET_REGISTRY.register("mathquiz_dataset")
class MathQuizDataset(Dataset):
    def __init__(self,
                player_key: Union[Literal[TEACHER_KEY], Literal[STUDENT_KEY]],
                filename: str,
                num_examples: int) -> None:
        super().__init__(output_key="math_question" if player_key == TEACHER_KEY else "answer")
        self.player_key = player_key
        self.filename = filename
        self.num_examples = num_examples

    def _load_examples(self):
        pass

    def get_dataset(self) -> Iterable[Example]:
        pass
