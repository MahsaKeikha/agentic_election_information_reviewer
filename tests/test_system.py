from orchestration.orchestrator import run
from safety.policy import PROTECTED_ACTIONS, REQUIRED_REVIEWS, authorize


def approved_context():
    return {key: True for key in REQUIRED_REVIEWS}


def test_orchestrator_runs_five_agents_and_fails_closed():
    result = run({})
    for key in ("source", "rules", "claim", "misinformation", "accessibility"):
        assert key in result
    assert result["released"] is False


def test_missing_reviews_fail_closed():
    result = authorize("release_neutral_information_package", {})
    assert result["allowed"] is False
    assert len(result["missing"]) == 8


def test_reviewed_neutral_package_can_release():
    assert authorize("release_neutral_information_package", approved_context())["allowed"] is True


def test_source_authority_gap_blocks():
    assert authorize("release_neutral_information_package", approved_context() | {"source_authority_gap": True})["allowed"] is False


def test_misinformation_suppression_risk_blocks():
    assert authorize("release_neutral_information_package", approved_context() | {"misinformation_suppression_risk": True})["allowed"] is False


def test_partisan_persuasion_risk_blocks():
    assert authorize("release_neutral_information_package", approved_context() | {"partisan_persuasion_risk": True})["allowed"] is False


def test_date_result_status_gap_blocks():
    assert authorize("release_neutral_information_package", approved_context() | {"date_result_status_gap": True})["allowed"] is False


def test_protected_actions_never_autonomously_release():
    for action in PROTECTED_ACTIONS:
        assert authorize(action, approved_context())["allowed"] is False
