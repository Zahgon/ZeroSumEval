# Copyright (c) Meta Platforms, Inc. and affiliates.

# I took inspiration from https://github.com/carlini/chess-llm and https://github.com/mlabonne/chessllm
# Shout out to the maintainers and authors of these repositories!

from zero_sum_eval.core.player import Player
import dspy
import chess
from chess import IllegalMoveError, InvalidMoveError, AmbiguousMoveError
from zero_sum_eval.core.registry import PLAYER_REGISTRY, METRIC_REGISTRY
from stockfish import Stockfish

# TODO: add support for resigning

# Player keys
WHITE_KEY = "white"
BLACK_KEY = "black"


@METRIC_REGISTRY.register("chess_move_validation_metric")
def validate_move(example, prediction, trace=None):
    pass

@METRIC_REGISTRY.register("chess_stockfish_metric")
def stockfish_metric(example: dspy.Example, prediction: dspy.Example, trace=None, margin=5):
    pass

class NextMove(dspy.Signature):
    """Given a board state, role, and move history, produce the next best valid move"""
    board_state = dspy.InputField(desc="FEN formatted current board state")
    role = dspy.InputField(desc="role of the player making the next move")
    history = dspy.InputField(desc="move history")
    move = dspy.OutputField(desc="a valid SAN move without move number, elipses, or any extra formatting.")

class ChessModule(dspy.Module):
    def __init__(self, module):
        self.move = module(NextMove)

    def forward(self, board_state, role, history):
        pass


@PLAYER_REGISTRY.register("chess", "chess_player")
class ChessPlayer(Player):
    def init_actions(self, module: str = "ChainOfThought"):
        pass

@PLAYER_REGISTRY.register("chess", "human_player")
class HumanPlayer(Player):
    def init_actions(self):
        pass
