import argparse
import pandas as pd
import numpy as np
import pdb

pd.set_option('future.no_silent_downcasting', True)

class Amendment:
    def __init__(self, name, points, variance):
        self.name = name
        self.points = points
        self.variance = variance

    def __gt__(self, other):
        # higher ranked amendments are greater than lower ranked amendments
        # amendments are ranked higher if they have more points, then less variance, then earlier names alphabetically
        return (self.points > other.points) or ((self.points == other.points) and (self.variance < other.variance)) or ((self.points == other.points) and (self.variance == other.variance) and (self.name < other.name))

    def __eq__(self, other):
        return (self.points == other.points) and (self.variance == other.variance) and (self.name == other.name)

    def __str__(self):
        return f"{self.name} (points: {self.points}) (var: {self.variance})"

def get_num_ballots(df: pd.DataFrame) -> int:
    return len(df)

def normalize_ballots(df: pd.DataFrame) -> pd.DataFrame:
    # remove timestamp and email address columns    
    df = df.copy(deep=True)
    df.drop(columns=['Timestamp', 'Email Address'], inplace=True)

    # keep only amendment names from column text
    df.rename(columns=lambda x: x[x.find('[')+1:x.find(']')] if x.count('[') == x.count(']') == 1 else x, inplace=True)

    return df

def tally_votes_adopt(df: pd.DataFrame, verbose=False):

    ballots = normalize_ballots(df)
    # confirm 11 different amendments
    if not len(ballots.columns)==11:
        raise ValueError(f"Expected 11 amendments (unique cols), got: {len(ballots.columns)}")

    num_ballots = get_num_ballots(ballots)
    print(f"{num_ballots} BALLOTS CAST... TALLYING RESULTS...\n")

    amendments = []

    # loop through amendments options
    for i, amend_name in enumerate(ballots.columns):
        amend_ranks = ballots[amend_name].tolist()
        amend_ranks = [int(x.replace('#', "")) for x in amend_ranks]
        amend_points = [(12-x) for x in amend_ranks]
        amendments.append(Amendment(amend_name, sum(amend_points), pd.Series(amend_points).var()))

    ranked_amendments = sorted(amendments, reverse=True)
    if verbose:
        print("\n".join([str(a) for a in ranked_amendments])+"\n")
    curr_rank = -1
    last_rank = -1
    last_points = -1
    last_var = -1
    num_adopted = 0
    threshold_reached = False
    last_line = ''
    for i, amend in enumerate(ranked_amendments):
        if (amend.points == last_points) and (amend.variance == last_var):
            curr_rank = last_rank
            print(f"#{curr_rank} (TIE): {amend.name} | points: {amend.points} | var: {amend.variance}")
        else:
            curr_rank = i+1
            if curr_rank > 5 and not threshold_reached:
                threshold_reached = True
                print("="*25 + "ADOPTION THRESHOLD" + "="*25)
            if i+1<len(ranked_amendments) and (amend.points == ranked_amendments[i+1].points) and (amend.variance == ranked_amendments[i+1].variance):
                print(f"#{curr_rank} (TIE): {amend.name} | points: {amend.points} | var: {amend.variance}")
            else:
                print(f"#{curr_rank}: {amend.name} | points: {amend.points} | var: {amend.variance}")
        
        if curr_rank <= 5:
            num_adopted = num_adopted + 1
         
        last_rank = curr_rank    
        last_points = amend.points
        last_var = amend.variance

    if num_adopted > 5:
        print(f"\n!!!CANNOT PROCEED, {num_adopted} AMENDMENTS ADOPTED!!!")
    else:
        print(f"\nADOPTED AMENDMENTS: {', '.join([a.name for a in ranked_amendments[:5]])}")

def tally_votes_ratify(df: pd.DataFrame, verbose=False):

    ballots = normalize_ballots(df)
    # confirm 5 different amendments
    if not len(ballots.columns)==6:
        raise ValueError(f"Expected 6 cols (5 amendments + delegation name), got: {len(ballots.columns)}")

    num_ballots = get_num_ballots(ballots)
    print(f"{num_ballots} BALLOTS CAST... TALLYING RESULTS...\n")

    ballots.replace('Yea', 1, inplace=True)
    ballots.replace('Nay', 0, inplace=True)
    delegation_amend_ratios = ballots.groupby('Select your delegation.').mean()
    if verbose:
        print(delegation_amend_ratios)
        print("\n")

    # set abstaining delegations to NaN, which will be skipped in mean calculation
    delegation_amend_votes = delegation_amend_ratios.mask(np.isclose(delegation_amend_ratios, 0.5), np.nan)

    # set delegations with majority vote yea to 1 and majority vote nay to 0, skipping NaNs for both
    delegation_amend_votes = delegation_amend_votes.mask(delegation_amend_votes>0.5, 1)
    delegation_amend_votes = delegation_amend_votes.mask(delegation_amend_votes<0.5, 0)

    # calculate pass rates with abstainers (np.isclose(delegation_amend_ratios, 0.5)) not in denominator
    amend_ratify_rates = delegation_amend_votes.mean(skipna=True)

    amendments = amend_ratify_rates.keys().tolist()
    assert not (np.nan >= 3/4)
    passing_amendments = amend_ratify_rates[amend_ratify_rates >= 3/4].keys().tolist()
    failing_amendments = [a for a in amendments if not a in passing_amendments]
    print(f"PASSING AMENDMENTS {len(passing_amendments)}: {', '.join(passing_amendments)}")
    print(f"FAILING AMENDMENTS {len(failing_amendments)}: {', '.join(failing_amendments)}")
