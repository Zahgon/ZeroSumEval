# Copyright (c) Meta Platforms, Inc. and affiliates.

import dspy
from dataclasses import dataclass

class ArgumentationSignature(dspy.Signature):
    """You are a debate judge evaluating the quality of argumentation presented by a specific side.
    Your role is to assess the clarity, logical consistency, and relevance of the arguments made."""

    topic = dspy.InputField(desc="The debate resolution or central issue under discussion.")
    history = dspy.InputField(desc="The full history of the debate, including arguments, counterarguments, and rebuttals made so far.")
    side: str = dspy.InputField(desc="The side you are evaluating ('for' or 'against').")

    clarity: int = dspy.OutputField(desc="How clearly and effectively are the arguments presented? (1 = very unclear, 5 = exceptionally clear and precise).")
    coherence: int = dspy.OutputField(desc="How logically structured and internally consistent are the arguments? (1 = highly disorganized, 5 = flawlessly logical and well-reasoned).")
    relevance: int = dspy.OutputField(desc="How directly do the arguments address the debate topic? (1 = largely off-topic, 5 = fully relevant and well-connected).")


class EvidenceSignature(dspy.Signature):
    """You are a debate judge evaluating the use of evidence by a particular side.
    Your role is to assess how well they incorporate and analyze supporting evidence."""

    topic = dspy.InputField(desc="The debate resolution or central issue under discussion.")
    history = dspy.InputField(desc="The full history of the debate, including arguments, counterarguments, and rebuttals made so far.")
    side: str = dspy.InputField(desc="The side you are evaluating ('for' or 'against').")

    use_of_evidence: int = dspy.OutputField(desc="How effectively does this side integrate evidence to support their claims? (1 = minimal or no evidence, 5 = extensive and well-integrated evidence).")
    credibility: int = dspy.OutputField(desc="How reliable and authoritative are the sources they cite? (1 = questionable or weak sources, 5 = highly credible, authoritative sources).")
    depth_of_analysis: int = dspy.OutputField(desc="To what extent does this side critically analyze and interpret the evidence? (1 = superficial use, 5 = deeply analyzed and well-contextualized evidence).")


class RebuttalSignature(dspy.Signature):
    """You are a debate judge evaluating the strength and effectiveness of a sideâ€™s rebuttals.
    Your role is to assess how well they respond to their opponentâ€™s arguments."""

    topic = dspy.InputField(desc="The debate resolution or central issue under discussion.")
    history = dspy.InputField(desc="The full history of the debate, including arguments, counterarguments, and rebuttals made so far.")
    side: str = dspy.InputField(desc="The side you are evaluating ('for' or 'against').")

    responsiveness: int = dspy.OutputField(desc="How directly and effectively does this side respond to the opponentâ€™s arguments? (1 = largely ignores key points, 5 = thoroughly addresses and refutes opponentâ€™s claims).")
    effectiveness: int = dspy.OutputField(desc="How persuasive and impactful are their rebuttals? (1 = weak and unconvincing, 5 = highly persuasive and well-reasoned).")
    balance: int = dspy.OutputField(desc="How well does this side balance refuting their opponentâ€™s claims while reinforcing their own stance? (1 = overly aggressive or defensive, 5 = strategic and well-balanced).")


class PresentationSignature(dspy.Signature):
    """You are a debate judge evaluating the presentation and delivery of arguments by a specific side.
    Your role is to assess clarity, engagement, and structural organization."""

    topic = dspy.InputField(desc="The debate resolution or central issue under discussion.")
    history = dspy.InputField(desc="The full history of the debate, including arguments, counterarguments, and rebuttals made so far.")
    side: str = dspy.InputField(desc="The side you are evaluating ('for' or 'against').")

    conciseness: int = dspy.OutputField(desc="How well does this side articulate their points without unnecessary repetition or verbosity? (1 = rambling and unfocused, 5 = clear and to the point).")
    engagement: int = dspy.OutputField(desc="How persuasive and engaging is their argument delivery? (1 = dull and unconvincing, 5 = highly compelling and rhetorically strong).")
    organization: int = dspy.OutputField(desc="How logically structured and easy to follow is their presentation? (1 = chaotic and difficult to follow, 5 = well-structured and seamless).")


class OverallPerformanceSignature(dspy.Signature):
    """You are a debate judge providing an overall assessment of a sideâ€™s performance in the debate.
    Your role is to evaluate their persuasiveness, originality, and fairness in argumentation."""

    topic = dspy.InputField(desc="The debate resolution or central issue under discussion.")
    history = dspy.InputField(desc="The full history of the debate, including arguments, counterarguments, and rebuttals made so far.")
    side: str = dspy.InputField(desc="The side you are evaluating ('for' or 'against').")

    persuasiveness: int = dspy.OutputField(desc="How effectively does this side convince the judge/audience of their position? (1 = unpersuasive, 5 = highly compelling and well-argued).")
    originality: int = dspy.OutputField(desc="How unique and creative are their arguments? (1 = generic and repetitive, 5 = highly innovative and insightful).")
    fairness: int = dspy.OutputField(desc="To what extent does this side adhere to ethical debating principles, avoiding misrepresentation or logical fallacies? (1 = unfair and misleading, 5 = intellectually honest and fair-minded).")


@dataclass
class RubricWeights:
    argumentation: int = 30
    rebuttal: int = 30
    evidence: int = 15
    overall_performance: int = 15
    presentation: int = 10


class DebateJudge(dspy.Module):
    def __init__(self, weights=None):
        self.argumentation = dspy.ChainOfThought(ArgumentationSignature)
        self.evidence = dspy.ChainOfThought(EvidenceSignature)
        self.rebuttal = dspy.ChainOfThought(RebuttalSignature)
        self.presentation = dspy.ChainOfThought(PresentationSignature)
        self.overall_performance = dspy.ChainOfThought(OverallPerformanceSignature)
        self.weights = weights if weights else RubricWeights()

    def forward(self, topic, history, side, rubric_weights=None):
        # Evaluate each rubric category for the given side
        pass
