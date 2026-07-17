# Lab 1 — Grade Evaluator & Organizer

## Grade Evaluator (Python)

```bash
python3 grade-evaluator.py
```

When prompted, type the CSV filename:

```
grades.csv
```

It prints the GPA, pass/fail status, and any assignments eligible for resubmission.

## Organizer (Bash)

```bash
chmod +x organizer.sh   # first time only
./organizer.sh
```

It archives `grades.csv` with a timestamp into `archive/`, creates a fresh empty
`grades.csv`, and logs the run to `organizer.log`.
