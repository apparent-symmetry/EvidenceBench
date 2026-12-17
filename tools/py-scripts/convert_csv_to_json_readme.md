## Script Usage

To use this script in order to convert files without making changes to this .py script, ensure your directory has the same architecture as this repository, and place all .CSV files to be converted into your 'turn-1,' 'turn-2,' or 'turn-3' directories. Then, run this script with:

"python convert_csv_to_json.py <turn-number>"

for instance, if you want to convert all CSV files in the turn-1 folder, you would enter:

"python convert_csv_to_json.py 1"

The output will be placed in the source folder. For instance, if converting "turn-1.A_gemini3.1pro_response.csv" from the turn-1 folder, then "turn-1.A_gemini3.1pro_response.json" will be placed in the same turn-1 folder.