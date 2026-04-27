# Copyright (c) Meta Platforms, Inc. and affiliates.

'''
Abstract class API to represent a game
'''
import logging
import importlib.metadata
from abc import ABC, abstractmethod
from copy import copy
import time
from typing import Dict, List

from zero_sum_eval.utils.types import ActionConfig, Action, InvalidMoveError
from zero_sum_eval.core.player import Move, PlayerDefinition
# Get the package version
try:
    __version__ = importlib.metadata.version("zero_sum_eval")
except importlib.metadata.PackageNotFoundError:
    __version__ = "unknown"



class GameState(ABC):
    def __init__(self, players: Dict, log_moves: bool = True):
        self._init_players(players)
        self.log_moves = log_moves
        self._log = {}

    def _init_players(self, players_config: Dict):
        """
        Initialize players based on the configuration.

        Creates player instances using the PLAYER_REGISTRY and adds them to the players dictionary.

        Args:
            players_config (Dict): Configuration dictionary containing player settings.
        """
        pass

    @abstractmethod
    def get_scores(self) -> Dict[str, float]:
        """
        Get the current scores of the players in the game.

        Returns:
            Dict[str, float]: A dictionary of player scores.
        """
        raise NotImplementedError


    @abstractmethod
    def update_game(self, move: Move):
        """
        Update the game state based on the given move.

        Args:
            move (str): The move to be applied to the game state.

        Raises:
            InvalidMoveError: If the move is not compatible with the current game state.

        This method advances the game given a move compatible with the current environment.
        """
        raise NotImplementedError

    @abstractmethod
    def is_over(self) -> bool:
        """
        Check if the game is in a terminal state.

        Returns:
            bool: True if the game is over, False otherwise.
        """
        return NotImplementedError

    @abstractmethod
    def get_next_action(self) -> Action:
        """
        Get the next action to be taken in the game.

        Returns:
            Action: The next action to be taken.
        """
        raise NotImplementedError

    def export(self) -> Dict:
        """
        Export the game state to a dictionary.

        Returns:
            dict: A dictionary representation of the game state.
        """
        new_dict = copy(self.__dict__)
        new_dict.pop("players")
        return self.__dict__

    @classmethod
    @abstractmethod
    def player_definitions(cls) -> List[PlayerDefinition]:
        """
        Get the definitions of all players in the game.

        Returns:
            List[PlayerDefinition]: A list of player definitions.
        """
        raise NotImplementedError

    def __init_subclass__(cls):
        """
        Wrapper to log moves and traces in the game state when the game is updated
        """
        super().__init_subclass__()

        def move_logging_wrapper(fn):
            def wrapped(self: GameState, move: Move):
                pass
            return wrapped

        cls.update_game = move_logging_wrapper(cls.update_game)

        def export_logging_wrapper(fn):
            def wrapped(self):
                # automatically add the next action and zseval version to the export
                pass
            return wrapped

        cls.export = export_logging_wrapper(cls.export)
