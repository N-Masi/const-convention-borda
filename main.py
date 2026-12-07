from helpers import *

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("ballots_file", type=str, help="path to the csv file containing ballot data")
    parser.add_argument("-a", "--adopt", action="store_true", help="tally delegate ballots for which of 11 amendments to adopt")
    parser.add_argument("-r", "--ratify", action="store_true", help="tally delegate ballots for which of 5 amendments to ratify")
    parser.add_argument("-v", "--verbose", action="store_true", help="print additional statistics during tabulation")
    args = parser.parse_args()

    ballot_path = args.ballots_file
    if not ballot_path.endswith(".xlsx"):
        raise ValueError("Ballot file must be an xlsx")
    df = pd.read_excel(ballot_path)

    if args.adopt:
        tally_votes_adopt(df.copy(deep=True), args.verbose)
    elif args.ratify:
        tally_votes_ratify(df.copy(deep=True), args.verbose)
    else:
        raise ValueError("Must include either '--adopt' or '--ratify' flag in calling the script")


if __name__ == "__main__":
    main()
