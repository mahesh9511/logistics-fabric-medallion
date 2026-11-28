# Data

The original course CSVs (`Account.csv`: 157 columns / 30 rows, `Equipment.csv`: 35 columns / 113 rows) are **not** committed: they come from the course and I do not have confirmed permission to republish them.

What is here instead:
- `schemas/` - column lists, types and null defaults for both entities (this is the contract the pipeline relies on).
- `generate_sample_data.py` - creates **synthetic** CSVs with the same headers into `data/sample/`.

## Run it
```
python data/generate_sample_data.py
```
Upload `data/sample/Account.csv` and `Equipment.csv` to `Files/Raw/in/Account/` and `Files/Raw/in/Equipment/` in the bronze lakehouse, then run the pipeline.
Counts on synthetic data: Account 30, Equipment 113 in every layer. Other validation numbers (e.g. 12 blank phones, total weight 5,132,250 lbs) were observed on the original course data and will differ.
