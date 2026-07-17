import csv
import sys
import os


TOTAL_WEIGHT = 100
FORMATIVE_WEIGHT = 60
SUMMATIVE_WEIGHT = 40
PASS_MARK = 50


def load_csv_data():
    """
    Prompts the user for a filename, checks if it exists,
    and extracts all fields into a list of dictionaries.
    """
    filename = input("Enter the name of the CSV file to process (e.g., grades.csv): ")

    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' was not found.")
        sys.exit(1)

    assignments = []

    try:
        with open(filename, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Convert numeric fields to floats for calculations
                assignments.append({
                    'assignment': row['assignment'],
                    'group': row['group'],
                    'score': float(row['score']),
                    'weight': float(row['weight'])
                })
        return assignments
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
        sys.exit(1)


def validate_scores(data):
    valid = True
    for item in data:
        if not 0 <= item['score'] <= 100:
            print(f"Error: '{item['assignment']}' has an invalid score "
                  f"of {item['score']:g}. Scores must be between 0 and 100.")
            valid = False
    return valid


def validate_weights(data):
    total = sum(item['weight'] for item in data)
    formative = sum(item['weight'] for item in data if item['group'] == 'Formative')
    summative = sum(item['weight'] for item in data if item['group'] == 'Summative')

    valid = True
    if round(total, 2) != TOTAL_WEIGHT:
        print(f"Error: All weights must add up to exactly {TOTAL_WEIGHT} "
              f"(found {total:g}).")
        valid = False
    if round(formative, 2) != FORMATIVE_WEIGHT:
        print(f"Error: Formative weights must add up to exactly "
              f"{FORMATIVE_WEIGHT} (found {formative:g}).")
        valid = False
    if round(summative, 2) != SUMMATIVE_WEIGHT:
        print(f"Error: Summative weights must add up to exactly "
              f"{SUMMATIVE_WEIGHT} (found {summative:g}).")
        valid = False
    return valid


def find_resubmission_candidates(data):
    failed = [item for item in data
              if item['group'] == 'Formative' and item['score'] < PASS_MARK]
    if not failed:
        return []
    highest_weight = max(item['weight'] for item in failed)
    return [item for item in failed if item['weight'] == highest_weight]


def evaluate_grades(data):
    """
    Implement your logic here.
    'data' is a list of dictionaries containing the assignment records.
    """
    print("\n--- Processing Grades ---")

    if not data:
        print("The CSV file is empty. No grades to process.")
        sys.exit(0)

    if not validate_scores(data):
        sys.exit(1)
    if not validate_weights(data):
        sys.exit(1)

    formative_earned = sum(item['score'] * item['weight'] / 100 for item in data
                           if item['group'] == 'Formative')
    summative_earned = sum(item['score'] * item['weight'] / 100 for item in data
                           if item['group'] == 'Summative')
    total_grade = formative_earned + summative_earned
    gpa = (total_grade / 100) * 5.0

    formative_pct = (formative_earned / FORMATIVE_WEIGHT) * 100
    summative_pct = (summative_earned / SUMMATIVE_WEIGHT) * 100
    status = "PASSED" if (formative_pct >= PASS_MARK
                          and summative_pct >= PASS_MARK) else "FAILED"

    print(f"\n{'Assignment':<40}{'Group':<12}{'Score':>8}{'Weight':>8}")
    print("-" * 68)
    for item in data:
        print(f"{item['assignment']:<40}{item['group']:<12}"
              f"{item['score']:>8.1f}{item['weight']:>8.1f}")
    print("-" * 68)

    print(f"\nFormative: {formative_earned:.2f}/{FORMATIVE_WEIGHT} "
          f"({formative_pct:.2f}%)")
    print(f"Summative: {summative_earned:.2f}/{SUMMATIVE_WEIGHT} "
          f"({summative_pct:.2f}%)")
    print(f"Total Grade: {total_grade:.2f}/100")
    print(f"GPA: {gpa:.3f}")
    print(f"Final Status: {status}")

    candidates = find_resubmission_candidates(data)
    if candidates:
        print("\nEligible for resubmission (failed formative, highest weight):")
        for item in candidates:
            print(f"  - {item['assignment']} "
                  f"(score: {item['score']:g}, weight: {item['weight']:g})")
    else:
        print("\nNo formative assignments are eligible for resubmission.")


if __name__ == "__main__":
    # 1. Load the data
    course_data = load_csv_data()

    # 2. Process the features
    evaluate_grades(course_data)
