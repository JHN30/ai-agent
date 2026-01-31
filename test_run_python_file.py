from functions.run_python_file import run_python_file

def test_run(working_dir, file_path, args=None):
    print(f"--- Running: {file_path} (Args: {args}) ---")
    result = run_python_file(working_dir, file_path, args)
    print(result)
    print("-" * 40 + "\n")

def main():
    # 1. Test help/usage
    test_run("calculator", "main.py")
    
    # 2. Test actual calculation
    test_run("calculator", "main.py", ["3 + 5"])
    
    # 3. Test existing test suite
    test_run("calculator", "tests.py")
    
    # 4. Security: Path traversal
    test_run("calculator", "../main.py")
    
    # 5. Error: Non-existent file
    test_run("calculator", "nonexistent.py")
    
    # 6. Error: Not a python file
    test_run("calculator", "lorem.txt")

if __name__ == "__main__":
    main()