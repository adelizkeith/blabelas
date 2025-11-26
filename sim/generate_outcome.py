from pitch_models import PitchOutcome, Tag
from outcome_probabilities import OutcomeWeights
from random import random


def generate_outcome(weights: OutcomeWeights, game_state: None) -> PitchOutcome:
    # We apply shifts first, then multipliers. This ordering is important because derived weights start at 0, meaning no multipliers can affect them before weight is shifted.
    apply_shifts(weights)
    apply_mults(weights)
    return select_weighted_outcome(weights)


def apply_shifts(weights: OutcomeWeights) -> None:
    return


def apply_mults(weights: OutcomeWeights) -> None:
    return


def select_weighted_outcome(weights: OutcomeWeights) -> PitchOutcome:
    # Intuition: we arrange the weights in a line of length total_weight, then choose a random position on that line.
    # We find which outcome represents that position by stepping through a weight-sized block and seeing if we've reached that position yet.
    # This algorithm is not numerically stable.
    # If future work requires stronger correctness guarantees around floating point weights, see https://www.keithschwarz.com/darts-dice-coins/ for ideas.
    total_weight = weights.get_total_weight()
    outcome_distance = random() * total_weight
    for outcome in PitchOutcome:
        weight = weights[outcome] if weights[outcome] else 0
        outcome_distance -= weight
        if (outcome_distance < 0):
            return outcome
    raise RuntimeError(f"Couldn't generate outcome; total weight {total_weight} never became negative with final value {outcome_distance}")
