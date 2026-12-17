import json
import os
import sys
from typing import Any, Dict

def load_json_file(file_path: str) -> Any:
    """
    Load AI's JSON response and the answer key JSON file to compare both files. Answer key is the reference file (obj2) and the AI's response is the file to compare (obj1).
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in '{file_path}': {e}")
        sys.exit(1)

def compare_json(
    obj1: Any,
    obj2: Any,
    key_field: str,
    path: str = ""
) -> Dict[str, Any]:
    
    """
    Round up the differences between the two JSON files and return a dictionary with the differences, depending on what was added, removed, or changed. The key_field is used to identify the unique fields in the JSON objects, and the path parameter is used to keep track of the current location in the JSON structure for a nested comparison output.
    """
    differences = {"added": {}, "removed": {}, "changed": {}}

    if isinstance(obj1, dict) and isinstance(obj2, dict):
        for key in obj1.keys() - obj2.keys():
            differences["removed"][path + key] = obj1[key]
        for key in obj2.keys() - obj1.keys():
            differences["added"][path + key] = obj2[key]
        for key in obj1.keys() & obj2.keys():
            sub_diff = compare_json(
                obj1[key],
                obj2[key],
                key_field,
                path + key + "."

                )
            
            for k in differences:
                differences[k].update(sub_diff[k])

    elif isinstance(obj1, list) and isinstance(obj2, list):

    # Create dictionaries for the modules in both JSON files using the key_field for comparison
        modules1 = {
            item[key_field]: item
            for item in obj1
        }

        modules2 = {
            item[key_field]: item
            for item in obj2
        }

        # Loop for comparison of the modules to find the differences and update the dictionary accordingly. The path is updated to reflect the current location in the JSON structure
        for item_name in modules1:
            if item_name not in modules2:
                differences["removed"][item_name] = modules1[item_name]

            else:
                sub_diff = compare_json(
                    modules1[item_name],
                    modules2[item_name],
                    key_field,
                    path + item_name + "."
                )

                for k in differences:
                    differences[k].update(sub_diff[k])

        # Find modules that are in obj2 but not in obj1 and add them to the "added" sectioin of the differences dictionary
        for item_name in modules2:
            if item_name not in modules1:
                differences["added"][item_name] = modules2[item_name]

    else:
        if obj1 != obj2:
            differences["changed"][path.rstrip(".")] = {"from": obj1, "to": obj2}

    return differences

def get_unique_filename(folder: str, base_name: str) -> str:
    """
    Returns a unique file name in the specified folder by appending a number to the base name if a file with the same name already exists.
    """
    base, ext = os.path.splitext(base_name)
    counter = 1
    file_path = os.path.join(folder, base_name)

    while os.path.exists(file_path):
        file_path = os.path.join(folder, f"{base}{counter}{ext}")
        counter += 1

    return file_path

if __name__ == "__main__":
    if len(sys.argv) != 5:
        print(
            "Usage: python difference_from_answerkey.py "
            "<model_response.json> <answer_key.json> <output_folder> <identifier_field>"
        )
        sys.exit(1)

    file1 = sys.argv[1]
    file2 = sys.argv[2]
    output_folder = sys.argv[3]
    key_field = sys.argv[4]

    if not os.path.isdir(output_folder):
        print(f"Error: You haven't made the '{output_folder}' folder yet. I'm not your mother,go make it yourself.")
        sys.exit(1)

    json1 = load_json_file(file1)
    json2 = load_json_file(file2)

    diff = compare_json(json1, json2, key_field)

    print("\nDifferences found:")
    print(json.dumps(diff, indent=4))

    response_name = os.path.basename(file1)
    response_base, _ = os.path.splitext(response_name)
    output_name = f"{response_base}_differences.json"

    output_file = get_unique_filename(output_folder, output_name)

    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(diff, f, indent=4, ensure_ascii=False)
        print(f"\nDifferences have been saved to '{output_file}', go check that file out so you can learn from your mistakes.")
    except OSError as e:
        print(f"There was a mishap, check the code, check the file, check everything!: {e}")
        sys.exit(1)