from AGENTS.review import prepare_review

ROLE = "official election rules context"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
