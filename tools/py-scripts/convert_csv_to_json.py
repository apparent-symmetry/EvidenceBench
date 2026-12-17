from pathlib import Path
import csv
import json
import sys

def convert_csv_to_json(source_file, output_file):
    """Convert a CSV file to JSON while reporting malformed rows."""

    with open(source_file, "r", encoding="utf-8-sig", newline="") as csv_file:
        reader = csv.DictReader(csv_file)

        expected_fields = len(reader.fieldnames)
        data = []

        for row_number, row in enumerate(reader, start=2):

            # DictReader stores extra fields under the key None.
            if None in row:
                extra_fields = row[None]

                print(
                    f"  WARNING: Row {row_number} contains "
                    f"{expected_fields + len(extra_fields)} fields; "
                    f"expected {expected_fields}."
                )
                print(f"           Extra fields: {extra_fields}")

            data.append(row)

    with open(output_file, "w", encoding="utf-8") as json_file:
        json.dump(data, json_file, indent=2, ensure_ascii=False)


def main():
    # Have the user specify which turn the response is from.
    if len(sys.argv) != 2:
        print("Usage: python convert_csv_to_json.py <turn-number>")
        print("Example: python convert_csv_to_json.py 1")
        sys.exit(1)

    turn_number = sys.argv[1]

    # Determine the repository root from this script's current location.
    repo_root = Path(__file__).resolve().parent.parent

    # Locate the requested turn in this specific repository/directory setup.
    turn_dir = repo_root / "cb-001" / f"turn-{turn_number}"
    source_dir = turn_dir / "responses"

    # Verify that the directory exists.
    if not source_dir.exists():
        print(f"Error: response directory not found:")
        print(source_dir)
        sys.exit(1)

    # Find all CSV files in the listed turn directory.
    csv_files = sorted(source_dir.glob("*.csv"))

    if not csv_files:
        print(f"No CSV files found in:")
        print(source_dir)
        sys.exit(1)

    print(f"Repository: {repo_root}")
    print(f"Turn: {turn_number}")
    print(f"Source: {source_dir}")
    print()

    for source_file in csv_files:
        output_file = source_file.with_suffix(".json")

        print(f"Converting:")
        print(f"  {source_file.name}")
        print(f"→ {output_file.name}")

        try:
            convert_csv_to_json(source_file, output_file)
            print("  Success.")
        except Exception as e:
            print(f"  ERROR: {e}")

        print()


if __name__ == "__main__":
    main()