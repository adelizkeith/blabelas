from pitch_models import PitchOutcome, Tag


class OutcomeWeights():

    weights: dict[PitchOutcome, float]

    def __init__(self, pitch_number: int) -> None:
        weights = dict()
        self.weights = weights
        for outcome in PitchOutcome:
            weights[outcome] = 0

        weights[PitchOutcome.BALL] = get_default_ball_weight(pitch_number)
        weights[PitchOutcome.STRIKE_LOOKING] = get_default_strike_looking_weight(pitch_number)
        weights[PitchOutcome.FOUL] = get_default_foul_weight(pitch_number)
        weights[PitchOutcome.STRIKE_SWINGING] = get_default_strike_swinging_weight(pitch_number)

        # Ball-in-play represents contact, either with the bat or the batter; multiple different pitch outcomes come from it.
        # Our per-pitch stats only give probabilities for ball-in-play, so individual outcomes must be calculated from that umbrella.
        ball_in_play_weight = get_default_ball_in_play_weight((pitch_number))
        weights[PitchOutcome.FLY_OUT] = 0.4 * ball_in_play_weight
        weights[PitchOutcome.FIELDED_OUT] = 0.3 * ball_in_play_weight
        weights[PitchOutcome.SINGLE] = 0.18 * ball_in_play_weight
        weights[PitchOutcome.DOUBLE] = 0.06 * ball_in_play_weight
        weights[PitchOutcome.HOME_RUN] = 0.045 * ball_in_play_weight
        weights[PitchOutcome.HIT_BY_PITCH] = 0.01 * ball_in_play_weight
        weights[PitchOutcome.TRIPLE] = 0.005 * ball_in_play_weight
        # We've finished generating the default probabilities. The remaining outcomes, like double plays, default to 0 because they are game-state dependent.

    def __getitem__(self, arg) -> float:
        return self.weights[arg]

    def __iter__(self):
        yield from self.weights

    def move_weight(self, source: PitchOutcome, destination: PitchOutcome, percent_moved: float) -> None:
        """
        Takes a percent of the weight from source and moves it to outcome. The total weight will remain unchanged.
        Example: A has weight 100, B has weight 0. move_weight(A,B,0.4) will move 40 from A to B, resulting in weights[A] == 60, weights[B] == 40.

        :param source: The outcome to take weight from.
        :param destination: The outcome to move weight to.
        :param percent_moved: A float representing how what percent of weight from source should be sent to destination. Must be in the range [0,1].
        """
        if percent_moved < 0 or percent_moved > 1:
            raise ValueError("percent_weight must be in the range [0,1]")
        weight_moved = self.weights[source] * percent_moved
        self.weights[source] -= weight_moved
        self.weights[destination] += weight_moved

    def multiply_weight(self, outcome: PitchOutcome, multiplier: float) -> None:
        """Makes a specific outcome more or less likely."""
        self.weights[outcome] *= multiplier

    def multiply_weight_in_tag(self, tag: Tag, multiplier: float) -> None:
        """Makes each outcome in a tag more or less likely."""
        for weight in self.weights:
            if tag in weight.tags:
                self.weights[weight] *= multiplier

    def get_total_weight(self) -> float:
        return sum(self.weights.values())


def get_default_ball_weight(pitch_number: int) -> int:
    # Default outcome weights usually add up to 10,000, but don't always.
    match pitch_number:
        case 1:
            return 4269  # For example, this should usually be the equivalent of 42.69%, but that cannot be relied on to be true consistently.
        case 2:
            return 3978
        case 3:
            return 3860
        case 4:
            return 3528
        case 5:
            return 3129
        case 6:
            return 2637
        case 7:
            return 2505
        case 8:
            return 2350
        case 9:
            return 2265
        case 10:
            return 2108
        case 11:
            return 2115
        case 12:
            return 2045
        case _:
            return 2045


def get_default_strike_looking_weight(pitch_number: int) -> int:
    match pitch_number:
        case 1:
            return 2866
        case 2:
            return 1666
        case 3:
            return 1285
        case 4:
            return 1170
        case 5:
            return 767
        case 6:
            return 440
        case 7:
            return 405
        case 8:
            return 382
        case 9:
            return 360
        case 10:
            return 320
        case 11:
            return 325
        case 12:
            return 356
        case _:
            return 356


def get_default_foul_weight(pitch_number: int) -> int:
    match pitch_number:
        case 1:
            return 1007
        case 2:
            return 1575
        case 3:
            return 1787
        case 4:
            return 1979
        case 5:
            return 2300
        case 6:
            return 2649
        case 7:
            return 2765
        case 8:
            return 2885
        case 9:
            return 2970
        case 10:
            return 3140
        case 11:
            return 3142
        case 12:
            return 3143
        case _:
            return 500  # Artificially decrease fouls to reduce likelihood of extremely long at-bats


def get_default_strike_swinging_weight(pitch_number: int) -> int:
    match pitch_number:
        case 1:
            return 582
        case 2:
            return 904
        case 3:
            return 994
        case 4:
            return 1057
        case 5:
            return 1120
        case 6:
            return 1154
        case 7:
            return 1104
        case 8:
            return 1062
        case 9:
            return 1031
        case 10:
            return 1033
        case 11:
            return 1049
        case 12:
            return 1058
        case _:
            return 1058


def get_default_ball_in_play_weight(pitch_number: int) -> int:
    match pitch_number:
        case 1:
            return 1276
        case 2:
            return 1877
        case 3:
            return 2073
        case 4:
            return 2266
        case 5:
            return 2685
        case 6:
            return 3119
        case 7:
            return 3220
        case 8:
            return 3322
        case 9:
            return 3374
        case 10:
            return 3400
        case 11:
            return 3369
        case 12:
            return 3398
        case _:
            return 3398

