from utils import read_dependencies, write_output

def collect_metadata(dependencies):
    metadata_list = []

    for dep in dependencies:
        metadata = {
            "name": dep,
            "version": "unknown",
            "description": "No description available"
        }
        metadata_list.append(metadata)

    return metadata_list

def main():
    dependencies = read_dependencies("dependencies.json")
    metadata = collect_metadata(dependencies)
    write_output("output.json", metadata)
    print("✅ Metadata collected and saved to output.json")

if __name__ == "__main__":
    main()