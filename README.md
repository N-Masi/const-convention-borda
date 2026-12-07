# Borda Count

This repository was developed by hand to do automatic tallying of delegate ballots submitted during the Constitutional Convention of HIST 2473 at Harvard University in Fall 2026.

The adoption round follows the Borda method for ranked choice voting. The top five amendments based on higher cumulative points are adopted by the Convention, with lower point variance as the tie-breaker. A tie that persists with variance accounted for and affects the adoption threshold of five requires delegates to submit new ballots.

The ratification round requires three-fourths of Delegations to support, where a Delegation is in support if the majority of its Delegates are. An evenly split Delegation abstains. Any number of the five adopted amendments may be ratified.

## Use

Run the program, pointing it at the xlsx data to tally (downloaded from Google Sheets):

`uv run main.py <path_to_round_1_xlsx_data> --adopt`

`uv run main.py <path_to_round_2_xlsx_data> --ratify`

Use the `--verbose` flag to print out tabulation statistics. It is suggested for the ratification vote.

## Testing

A suite of tests have been developed to ensure algorithmic correctness. To run the tests:

`python3 -m pytest`
