"""The shape that every answer from the AI must have. The AI writes free text, so we never trust it:
each answer is checked with pydantic before the rest of the app sees it.
A pydantic class lists the fields we expect and their types. If the AI sends something else
(a missing field, a word where a number should be...), pydantic raises a ValidationError and we use our own rules instead."""
from typing import List, Union

from pydantic import BaseModel, StrictFloat, StrictInt, ValidationError, field_validator

from constants import VERDICTS

MAX_REASON_LENGTH = 300


def cut_reason(text):
    """Keeps a reason short enough for the screen and the database."""
    return text.strip()[:MAX_REASON_LENGTH]


class FitResult(BaseModel):
    """The AI's opinion about ONE mentor (Smart Match)."""
    mentor_id: StrictInt  # "Strict" means "5" (text) and True are refused, only a real whole number is allowed
    fit: Union[StrictInt, StrictFloat]  # a number such as 85 or 85.5
    reason: str = ""  # optional: the default is an empty text

    @field_validator("fit")
    @classmethod
    def keep_fit_between_0_and_100(cls, value):
        rounded = round(value)
        return max(0, min(100, rounded))

    @field_validator("reason")
    @classmethod
    def keep_reason_short(cls, value):
        return cut_reason(value)


class SmartMatchAnswer(BaseModel):
    """The whole answer of Smart Match: {"results": [{"mentor_id": 1, "fit": 80, "reason": "..."}]}."""
    results: List[FitResult]


class PulseAnswer(BaseModel):
    """The whole answer of the Pulse review: {"verdict": "watch", "reason": "..."}."""
    verdict: str
    reason: str = ""

    @field_validator("verdict")
    @classmethod
    def verdict_must_be_one_we_know(cls, value):
        if value not in VERDICTS:
            raise ValueError("verdict must be one of " + ", ".join(VERDICTS))
        return value

    @field_validator("reason")
    @classmethod
    def keep_reason_short(cls, value):
        return cut_reason(value)


def check_answer(schema, answer):
    """Checks the AI's answer (a dictionary, or None) against a pydantic class.
    Returns the checked object, or None when there was no answer or it has the wrong shape."""
    if answer is None:
        return None
    try:
        return schema.model_validate(answer)  # model_validate checks a dictionary and builds the object
    except ValidationError:
        return None
