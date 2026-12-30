from app.ai_director import RuleBasedAIDirector


def test_director_maps_left_to_ptz_move():
    director = RuleBasedAIDirector()

    decision = director.decide("left")

    assert decision.action == "ptz_move"
    assert decision.move is not None
    assert decision.move.pan < 0
    assert decision.needs_frame is False


def test_director_maps_stop_to_ptz_stop():
    director = RuleBasedAIDirector()

    decision = director.decide("stop")

    assert decision.action == "ptz_stop"


def test_director_marks_visual_question_as_frame_needed():
    director = RuleBasedAIDirector()

    decision = director.decide("Was siehst du gerade?", has_frame=False)

    assert decision.action == "describe_frame"
    assert decision.needs_frame is True
    assert decision.confidence < 0.5


def test_director_routes_target_selection_to_vision():
    director = RuleBasedAIDirector()

    decision = director.decide("Zentriere die Person links", has_frame=True)

    assert decision.action == "describe_frame"
    assert decision.needs_frame is True
