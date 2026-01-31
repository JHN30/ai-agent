from functions.get_files_info import get_files_info

def run_test(working_dir, target_dir, label):
    print(f"get_files_info(\"{working_dir}\", \"{target_dir}\"):")
    print(f"Result for {label}:")
    result = get_files_info(working_dir, target_dir)
    # Indent the result for cleaner reading
    indented_result = "\n".join([f"    {line}" for line in result.split("\n")])
    print(indented_result)
    print()

def main():
    # Case 1: Valid current directory
    run_test("calculator", ".", "current directory")
    
    # Case 2: Valid subdirectory
    run_test("calculator", "pkg", "'pkg' directory")
    
    # Case 3: Outside path (Absolute)
    run_test("calculator", "/bin", "'/bin' directory")
    
    # Case 4: Outside path (Relative traversal)
    run_test("calculator", "../", "'../' directory")

if __name__ == "__main__":
    main()