from enum import Enum, StrEnum, auto


class Tag(StrEnum):

    # Tags should only be used for calculations regarding weights.
    # Other calculations, like defining which outcomes end at-bats, should be in generate_outcome.

    HIT = auto()
    OUT = auto()
    UNUSUAL = auto()
    FAVORS_PITCHER = auto()
    FAVORS_BATTER = auto()


class PitchOutcome(Enum):

    def __init__(self, id: int, tags: list[Tag] = []):
        self.id = id
        self.tags = tags

    BALL = (auto(), [Tag.FAVORS_BATTER])
    STRIKE_SWINGING = (auto(), [Tag.FAVORS_PITCHER])
    STRIKE_LOOKING = (auto(), [Tag.FAVORS_PITCHER])
    HIT_BY_PITCH = (auto(), [Tag.UNUSUAL, Tag.FAVORS_BATTER])
    FOUL = (auto(), [Tag.FAVORS_PITCHER])
    FIELDED_OUT = (auto(), [Tag.OUT, Tag.FAVORS_PITCHER])
    FIELDER_CHOICE = (auto(), [Tag.OUT, Tag.FAVORS_PITCHER])
    DOUBLE_PLAY = (auto(), [Tag.OUT, Tag.UNUSUAL, Tag.FAVORS_PITCHER])
    TRIPLE_PLAY = (auto(), [Tag.OUT, Tag.UNUSUAL, Tag.FAVORS_PITCHER])
    FLY_OUT = (auto(), [Tag.OUT, Tag.FAVORS_PITCHER])
    ADVANCE_ON_FLY_OUT = (auto(), [Tag.OUT])
    SINGLE = (auto(), [Tag.HIT, Tag.FAVORS_BATTER])
    DOUBLE = (auto(), [Tag.HIT, Tag.FAVORS_BATTER])
    TRIPLE = (auto(), [Tag.HIT, Tag.FAVORS_BATTER])
    HOME_RUN = (auto(), [Tag.HIT, Tag.FAVORS_BATTER])
