def list_files(directory: str) -> list:
    """Lists files in a given directory."""
    return [f"{directory}/file1.txt", f"{directory}/file2.log"]

def read_file(filepath: str) -> str:
    """Reads content from a file."""
    return f"Content of {filepath}"

def write_file(filepath: str, content: str) -> str:
    """Writes content to a file."""
    return f"Successfully wrote to {filepath}"

def move_file(source: str, destination: str) -> str:
    """Moves a file from source to destination."""
    return f"Moved {source} to {destination}"

def compress_files(file_list: list, output_archive: str) -> str:
    """Compresses a list of files into an archive."""
    return f"Successfully compressed {len(file_list)} files into {output_archive}"

def get_metadata(filepath: str) -> dict:
    """Retrieves metadata for a file."""
    return {"size": "1024 bytes", "owner": "admin", "permissions": "rw-r--r--"}

TOOLS = [list_files, read_file, write_file, move_file, compress_files, get_metadata]
