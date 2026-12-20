from AGENTS.review import prepare_review

ROLE = "clear neutral voter information"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
