from AGENTS.review import prepare_review

ROLE = "source provenance and date validation"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
