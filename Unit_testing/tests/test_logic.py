import pytest
from app.logic import is_eligible_candidate

def test_eligible_user():
    assert is_eligible_candidate(60000,25,'employed')==True

def test_under_income_user():
    assert is_eligible_candidate(40000,26,'employed')==False


def test_under_age_user():
    assert is_eligible_candidate(64000,20,'employed')==False  

def test_unemployed_user():
    assert is_eligible_candidate(70000,26,'unemployed')==False

def test_boundary_case():
    assert is_eligible_candidate(50000,21,'employed')==True