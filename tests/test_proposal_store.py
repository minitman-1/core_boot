import pytest

from app.models import CameraSuggestion
from app.proposal_store import CameraProposalStore


def suggestion(**overrides):
    values = {
        "pan": "right",
        "tilt": "hold",
        "zoom": "in",
        "strength": "small",
        "reason": "Center the selected subject.",
    }
    values.update(overrides)
    return CameraSuggestion(**values)


def test_proposal_maps_semantic_directions_and_is_one_time():
    store = CameraProposalStore()

    proposal = store.create(suggestion())

    assert proposal is not None
    assert proposal.move.pan > 0
    assert proposal.move.tilt == 0
    assert proposal.move.zoom > 0
    assert store.consume(proposal.id) == proposal
    with pytest.raises(ValueError, match="already used"):
        store.consume(proposal.id)


def test_proposal_is_not_created_for_hold_only_suggestion():
    store = CameraProposalStore()

    proposal = store.create(suggestion(pan="hold", zoom="hold"))

    assert proposal is None


def test_expired_proposal_cannot_be_confirmed():
    store = CameraProposalStore(ttl_seconds=0)
    proposal = store.create(suggestion())

    assert proposal is not None
    with pytest.raises(ValueError, match="expired"):
        store.consume(proposal.id)
