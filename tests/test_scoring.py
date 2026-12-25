"""Unit tests for scoring.py."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scoring import skill_match_percent, validate_score


def test_validate_score_accepts_range():
    assert validate_score(0) == 0
    assert validate_score(95.5) == 95.5
    assert validate_score(100) == 100


def test_validate_score_rejects_out_of_range():
    with pytest.raises(ValueError):
        validate_score(101)
    with pytest.raises(ValueError):
        validate_score(-1)


def test_skill_match_percent():
    assert skill_match_percent(["Python", "FastAPI"], ["python", "fastapi", "SQL"]) == 100
    assert skill_match_percent(["Python", "Java", "SQL", "Docker"], ["Python", "SQL"]) == 50
    assert skill_match_percent([], ["Python"]) == 100
    assert skill_match_percent([" Python "], ["PYTHON"]) == 100
