from functions.write_file import write_file

def run_test(working_dir, file_path, content):
    print(f"write_file(\"{working_dir}\", \"{file_path}\", \"{content[:20]}...\"):")
    result = write_file(working_dir, file_path, content)
    print(f"    {result}\n")

def main():
    # Test 1: Write a new file in the root of the sandbox
    run_test("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    
    # Test 2: Write a file inside a subdirectory (creating it if needed)
    run_test("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    
    # Test 3: Attempt to write outside the sandbox (Security Test)
    run_test("calculator", "/tmp/temp.txt", "this should not be allowed")

if __name__ == "__main__":
    main()