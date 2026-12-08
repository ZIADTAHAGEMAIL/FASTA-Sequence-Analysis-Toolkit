# FASTA Sequence Analysis Toolkit (GUI)

## Requirements
- Python 3.10+
- Tkinter (usually included with Python)
- No third-party packages

## Run
Open a terminal in this folder and run:

```bash
python main.py
```

Choose a FASTA file with Browse, optionally enter a motif such as `ATG`,
click Analyze FASTA, and select a result row to inspect its details.
Click Export TXT + CSV to save reports in a folder.

Try `data/sample_sequences.fasta` first.

## Tests
```bash
python -m unittest discover -s tests -v
```

## Rules
Accepted DNA characters: A, C, G, T, N. N is an ambiguous/unknown base.
Invalid characters are reported, never silently removed. GC% is calculated
as (G+C)/(A+C+G+T)*100, excluding N from the denominator. N% is N divided
by total sequence length. Motif search checks the entered motif and its
reverse complement, includes overlapping matches, and reports 0-based
and 1-based start positions.

## Design
The project uses simple functions, dictionaries, and lists. It has no
user-defined classes, inheritance, or external packages.
