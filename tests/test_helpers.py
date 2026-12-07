import pytest
from helpers import *
import pandas as pd


@pytest.mark.parametrize(
    "a1, a2",
    [
        (Amendment("alpha", points=2, variance=0), Amendment("beta", points=1, variance=0)),
        (Amendment("alpha", points=2, variance=2), Amendment("beta", points=1, variance=1)),
        (Amendment("alpha", points=2, variance=1), Amendment("beta", points=2, variance=2)),
        (Amendment("alpha", points=2, variance=2), Amendment("beta", points=2, variance=2)),
        (Amendment("delta", points=2, variance=0), Amendment("charlie", points=1, variance=0)),
        (Amendment("delta", points=2, variance=2), Amendment("charlie", points=1, variance=1)),
        (Amendment("delta", points=2, variance=1), Amendment("charlie", points=2, variance=2)),
    ]
)
def test_amendment_ranking(a1, a2):
    assert a1 > a2

def test_borda_adopt_two_responses(capsys):
    df = pd.read_excel("tests/data/adoption/testing_responses.xlsx")

    tally_votes_adopt(df)
    captured = capsys.readouterr()
    cap_out = captured.out
    expected = \
'''2 BALLOTS CAST... TALLYING RESULTS...

#1: Jimmy Carter PEANUT Amend. | points: 21 | var: 0.5
#2: Freedom of Thought Amend. | points: 19 | var: 0.5
#3: Gov't of the People Amend. | points: 17 | var: 0.5
#4: Environmental Stewardship Amend. (ESA) | points: 15 | var: 0.5
#5: Natural Persons Amend. | points: 13 | var: 0.5
=========================ADOPTION THRESHOLD=========================
#6: Responsible Firearm Ownership Amend. | points: 12 | var: 50.0
#7: Immigration Court Due Process Amend. | points: 11 | var: 0.5
#8: Pleading the Vth (Article) Amend. | points: 9 | var: 0.5
#9: VRA of Today | points: 7 | var: 0.5
#10: Democracy Not Dollars Amend. | points: 5 | var: 0.5
#11: Power of Constitutional Review Amend. | points: 3 | var: 0.5

ADOPTED AMENDMENTS: Jimmy Carter PEANUT Amend., Freedom of Thought Amend., Gov't of the People Amend., Environmental Stewardship Amend. (ESA), Natural Persons Amend.
'''
    assert cap_out == expected
    assert get_num_ballots(df) == 2
    assert len(normalize_ballots(df).columns) == 11

def test_borda_adopt_one_response(capsys):
    df = pd.read_excel("tests/data/adoption/single_response.xlsx")

    tally_votes_adopt(df)
    captured = capsys.readouterr()
    cap_out = captured.out
    expected = \
'''1 BALLOTS CAST... TALLYING RESULTS...

#1: Jimmy Carter PEANUT Amend. | points: 11 | var: nan
#2: Freedom of Thought Amend. | points: 10 | var: nan
#3: Gov't of the People Amend. | points: 9 | var: nan
#4: Environmental Stewardship Amend. (ESA) | points: 8 | var: nan
#5: Natural Persons Amend. | points: 7 | var: nan
=========================ADOPTION THRESHOLD=========================
#6: Immigration Court Due Process Amend. | points: 6 | var: nan
#7: Pleading the Vth (Article) Amend. | points: 5 | var: nan
#8: VRA of Today | points: 4 | var: nan
#9: Democracy Not Dollars Amend. | points: 3 | var: nan
#10: Power of Constitutional Review Amend. | points: 2 | var: nan
#11: Responsible Firearm Ownership Amend. | points: 1 | var: nan

ADOPTED AMENDMENTS: Jimmy Carter PEANUT Amend., Freedom of Thought Amend., Gov't of the People Amend., Environmental Stewardship Amend. (ESA), Natural Persons Amend.
'''
    assert cap_out == expected
    assert get_num_ballots(df) == 1
    assert len(normalize_ballots(df).columns) == 11

def test_borda_adopt_four_response(capsys):
    df = pd.read_excel("tests/data/adoption/four_responses.xlsx")

    tally_votes_adopt(df)
    captured = capsys.readouterr()
    cap_out = captured.out
    expected = \
'''4 BALLOTS CAST... TALLYING RESULTS...

#1: Jimmy Carter PEANUT Amend. | points: 44 | var: 0.0
#2: Freedom of Thought Amend. | points: 39 | var: 0.25
#3: Gov't of the People Amend. | points: 37 | var: 0.25
#4: Environmental Stewardship Amend. (ESA) | points: 31 | var: 0.25
#5: Natural Persons Amend. | points: 29 | var: 0.25
=========================ADOPTION THRESHOLD=========================
#6: Immigration Court Due Process Amend. | points: 24 | var: 0.0
#7: Pleading the Vth (Article) Amend. | points: 20 | var: 0.0
#8: VRA of Today | points: 16 | var: 0.0
#9: Democracy Not Dollars Amend. | points: 12 | var: 0.0
#10: Power of Constitutional Review Amend. | points: 8 | var: 0.0
#11: Responsible Firearm Ownership Amend. | points: 4 | var: 0.0

ADOPTED AMENDMENTS: Jimmy Carter PEANUT Amend., Freedom of Thought Amend., Gov't of the People Amend., Environmental Stewardship Amend. (ESA), Natural Persons Amend.
'''
    assert cap_out == expected
    assert get_num_ballots(df) == 4
    assert len(normalize_ballots(df).columns) == 11

def test_borda_adopt_tied_response(capsys):
    df = pd.read_excel("tests/data/adoption/tied_responses.xlsx")

    tally_votes_adopt(df)
    captured = capsys.readouterr()
    cap_out = captured.out
    expected = \
'''4 BALLOTS CAST... TALLYING RESULTS...

#1: Jimmy Carter PEANUT Amend. | points: 44 | var: 0.0
#2 (TIE): Freedom of Thought Amend. | points: 38 | var: 0.3333333333333333
#2 (TIE): Gov't of the People Amend. | points: 38 | var: 0.3333333333333333
#4 (TIE): Environmental Stewardship Amend. (ESA) | points: 30 | var: 0.3333333333333333
#4 (TIE): Natural Persons Amend. | points: 30 | var: 0.3333333333333333
=========================ADOPTION THRESHOLD=========================
#6: Immigration Court Due Process Amend. | points: 24 | var: 0.0
#7: Pleading the Vth (Article) Amend. | points: 20 | var: 0.0
#8: VRA of Today | points: 16 | var: 0.0
#9: Democracy Not Dollars Amend. | points: 12 | var: 0.0
#10: Power of Constitutional Review Amend. | points: 8 | var: 0.0
#11: Responsible Firearm Ownership Amend. | points: 4 | var: 0.0

ADOPTED AMENDMENTS: Jimmy Carter PEANUT Amend., Freedom of Thought Amend., Gov't of the People Amend., Environmental Stewardship Amend. (ESA), Natural Persons Amend.
'''
    assert cap_out == expected
    assert get_num_ballots(df) == 4
    assert len(normalize_ballots(df).columns) == 11

def test_borda_adopt_tied_response_needing_recount(capsys):
    df = pd.read_excel("tests/data/adoption/tied_past_threshold_responses.xlsx")

    tally_votes_adopt(df)
    captured = capsys.readouterr()
    cap_out = captured.out
    expected = \
'''2 BALLOTS CAST... TALLYING RESULTS...

#1: Jimmy Carter PEANUT Amend. | points: 22 | var: 0.0
#2: Freedom of Thought Amend. | points: 20 | var: 0.0
#3: Gov't of the People Amend. | points: 18 | var: 0.0
#4: Environmental Stewardship Amend. (ESA) | points: 16 | var: 0.0
#5 (TIE): Immigration Court Due Process Amend. | points: 13 | var: 0.5
#5 (TIE): Natural Persons Amend. | points: 13 | var: 0.5
=========================ADOPTION THRESHOLD=========================
#7: Pleading the Vth (Article) Amend. | points: 10 | var: 0.0
#8: VRA of Today | points: 8 | var: 0.0
#9: Democracy Not Dollars Amend. | points: 6 | var: 0.0
#10: Power of Constitutional Review Amend. | points: 4 | var: 0.0
#11: Responsible Firearm Ownership Amend. | points: 2 | var: 0.0

!!!CANNOT PROCEED, 6 AMENDMENTS ADOPTED!!!
'''
    assert cap_out == expected
    assert get_num_ballots(df) == 2
    assert len(normalize_ballots(df).columns) == 11

def test_ratification_four_delegations(capsys):
    df = pd.read_excel("tests/data/ratification/ratification_responses.xlsx")

    tally_votes_ratify(df)
    captured = capsys.readouterr()
    cap_out = captured.out
    expected = \
'''8 BALLOTS CAST... TALLYING RESULTS...

PASSING AMENDMENTS 4: Jimmy Carter PEANUT Amend., Gov't of the People Amend., Environmental Stewardship Amend. (ESA), Natural Persons Amend.
FAILING AMENDMENTS 1: Freedom of Thought Amend.
'''
    assert cap_out == expected
    assert get_num_ballots(df) == 8
    assert len(normalize_ballots(df).columns) == 6

def test_ratification_five_delegations(capsys):
    df = pd.read_excel("tests/data/ratification/ratification_responses_plus_one_abstaining.xlsx")

    tally_votes_ratify(df)
    captured = capsys.readouterr()
    cap_out = captured.out
    expected = \
'''10 BALLOTS CAST... TALLYING RESULTS...

PASSING AMENDMENTS 4: Jimmy Carter PEANUT Amend., Gov't of the People Amend., Environmental Stewardship Amend. (ESA), Natural Persons Amend.
FAILING AMENDMENTS 1: Freedom of Thought Amend.
'''
    assert cap_out == expected
    assert get_num_ballots(df) == 10
    assert len(normalize_ballots(df).columns) == 6

def test_ratification_two_thirds_fails(capsys):
    df = pd.read_excel("tests/data/ratification/ratification_responses_two_thirds_fails.xlsx")

    tally_votes_ratify(df)
    captured = capsys.readouterr()
    cap_out = captured.out
    expected = \
'''8 BALLOTS CAST... TALLYING RESULTS...

PASSING AMENDMENTS 3: Jimmy Carter PEANUT Amend., Gov't of the People Amend., Environmental Stewardship Amend. (ESA)
FAILING AMENDMENTS 2: Freedom of Thought Amend., Natural Persons Amend.
'''
    assert cap_out == expected
    assert get_num_ballots(df) == 8
    assert len(normalize_ballots(df).columns) == 6

def test_ratification_single_response(capsys):
    df = pd.read_excel("tests/data/ratification/ratification_single_response.xlsx")

    tally_votes_ratify(df)
    captured = capsys.readouterr()
    cap_out = captured.out
    expected = \
'''1 BALLOTS CAST... TALLYING RESULTS...

PASSING AMENDMENTS 2: Jimmy Carter PEANUT Amend., Gov't of the People Amend.
FAILING AMENDMENTS 3: Freedom of Thought Amend., Environmental Stewardship Amend. (ESA), Natural Persons Amend.
'''
    assert cap_out == expected
    assert get_num_ballots(df) == 1
    assert len(normalize_ballots(df).columns) == 6

def test_ratification_all_abstain_fails(capsys):
    df = pd.read_excel("tests/data/ratification/ratification_responses_all_abstain.xlsx")

    tally_votes_ratify(df)
    captured = capsys.readouterr()
    cap_out = captured.out
    expected = \
'''4 BALLOTS CAST... TALLYING RESULTS...

PASSING AMENDMENTS 0: 
FAILING AMENDMENTS 5: Jimmy Carter PEANUT Amend., Freedom of Thought Amend., Gov't of the People Amend., Environmental Stewardship Amend. (ESA), Natural Persons Amend.
'''
    assert cap_out == expected
    assert get_num_ballots(df) == 4
    assert len(normalize_ballots(df).columns) == 6
