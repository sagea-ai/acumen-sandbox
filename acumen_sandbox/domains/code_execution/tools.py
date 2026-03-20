def run_code(filepath: str) -> str:
    """Runs a code file."""
    return f"Execution of {filepath} successful. Output: Hello World"

def run_tests(test_filepath: str) -> str:
    """Runs a test suite."""
    return f"Tests in {test_filepath} passed: 5/5."

def read_file(filepath: str) -> str:
    """Reads a file's content."""
    return "import os\nprint('Hello World')"

def write_file(filepath: str, content: str) -> str:
    """Writes content to a file."""
    return f"Successfully wrote {len(content)} bytes to {filepath}."

def install_package(package_name: str) -> str:
    """Installs a python package."""
    return f"Successfully installed {package_name}."

def get_error_trace(execution_id: str) -> str:
    """Retrieves the error trace of a failed execution."""
    return "Traceback (most recent call last):\n  File 'script.py', line 1, in <module>\nNameError: name 'foo' is not defined"

TOOLS = [run_code, run_tests, read_file, write_file, install_package, get_error_trace]
