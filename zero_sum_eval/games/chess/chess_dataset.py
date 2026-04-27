# Copyright (c) Meta Platforms, Inc. and affiliates.

from typing import Iterable, Literal, Optional, Union
import json
from dspy import Example
import re
import chess
from datasets import load_dataset
from zero_sum_eval.utils.types import Dataset
from zero_sum_eval.core.registry import DATASET_REGISTRY


@DATASET_REGISTRY.register("chess_dataset")
class ChessDataset(Dataset):
    def __init__(self, filename: str, player_key: str, num_examples: Optional[int] = None) -> None:
        super().__init__(output_key="move")
        self.filename = filename
        self.player_key = player_key
        self.num_examples = num_examples

    def _load_examples(self):
        pass

    def get_dataset(self) -> Iterable[Example]:
        pass

@DATASET_REGISTRY.register("chess_puzzle_dataset")
class ChessPuzzleDataset(Dataset):
    def __init__(self, player_key: str, num_examples: int = 20) -> None:
        super().__init__(output_key="move")
        self.player_key = player_key
        self.num_examples = num_examples

    def _get_board(self, ex: dict) -> chess.Board:
        pass

    def get_dataset(self) -> Iterable[Example]:
        pass
