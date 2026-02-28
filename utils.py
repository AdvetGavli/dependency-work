import json

def read_dependencies(file_path):
    with open(file_path, "r") as file:
        data = json.load(file)
    return data["dependencies"]

def write_output(file_path, data):
    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)