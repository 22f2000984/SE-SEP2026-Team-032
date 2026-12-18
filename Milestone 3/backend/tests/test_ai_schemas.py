"""Every answer of the AI is checked with pydantic before the app uses it (services/ai_schemas.py)."""
from services.ai_schemas import PulseAnswer, SmartMatchAnswer, check_answer


def test_good_smart_match_answer_is_accepted():
    answer = {"results": [{"mentor_id": 4, "fit": 85, "reason": "Both talk about SQL"}]}
    checked = check_answer(SmartMatchAnswer, answer)
    assert checked.results[0].mentor_id == 4
    assert checked.results[0].fit == 85


def test_fit_is_rounded_and_kept_between_0_and_100():
    answer = {"results": [{"mentor_id": 1, "fit": 250}, {"mentor_id": 2, "fit": -7}, {"mentor_id": 3, "fit": 84.6}]}
    fits = [item.fit for item in check_answer(SmartMatchAnswer, answer).results]
    assert fits == [100, 0, 85]


def test_long_reason_is_cut_to_300_characters():
    answer = {"results": [{"mentor_id": 1, "fit": 50, "reason": "x" * 500}]}
    assert len(check_answer(SmartMatchAnswer, answer).results[0].reason) == 300


def test_wrong_shapes_are_refused():
    bad_answers = [
        None,
        {"results": "nonsense"},
        {"results": [{"mentor_id": "1", "fit": 80}]},    # the id is text
        {"results": [{"mentor_id": 1, "fit": "high"}]},  # the fit is a word
        {"results": [{"mentor_id": 1, "fit": True}]},    # True is not a number here
        {"results": [{"fit": 80}]},                      # no mentor_id
        {"other": []},                                   # no results
    ]
    for answer in bad_answers:
        assert check_answer(SmartMatchAnswer, answer) is None


def test_pulse_answer_accepts_only_known_verdicts():
    good = check_answer(PulseAnswer, {"verdict": "watch", "reason": "Mild worry."})
    assert good.verdict == "watch"
    assert check_answer(PulseAnswer, {"verdict": "terrible", "reason": "?"}) is None
    assert check_answer(PulseAnswer, {"reason": "no verdict"}) is None
    assert check_answer(PulseAnswer, {"verdict": ["watch"]}) is None
