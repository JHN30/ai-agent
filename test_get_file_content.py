from functions.get_file_content import get_file_content

def run_tests():
    print("--- Starting Tests ---")

    # 1. Test Lorem Ipsum (Truncation Test)
    print("Testing Truncation (lorem.txt):")
    lorem_result = get_file_content("calculator", "lorem.txt")
    print(f"Length: {len(lorem_result)} characters")
    if "truncated" in lorem_result:
        print("Status: Properly truncated.")
    else:
        print("Status: Truncation failed or file too small.")
    
    print("-" * 20)

    # 2. Test valid files
    print("Testing valid main.py:")
    print(get_file_content("calculator", "main.py"))
    
    print("\nTesting valid pkg/calculator.py:")
    print(get_file_content("calculator", "pkg/calculator.py"))

    print("-" * 20)

    # 3. Test out-of-bounds (Security)
    print("Testing security (/bin/cat):")
    print(get_file_content("calculator", "/bin/cat"))

    # 4. Test non-existent file
    print("\nTesting missing file (pkg/does_not_exist.py):")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))

if __name__ == "__main__":
    run_tests()