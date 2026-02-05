import sys

if __name__ == "__main__":
    args = sys.argv
    argc = len(args)
    print("=== Command Quest ===")
    if argc == 1:
        print("No arguments provided!")
    print("Program name:", args[0])
    if 1 < argc:
        print("Arguments received:", argc - 1)
    i = 1
    while (i < argc):
        print(f"Argument {i}:", args[i])
        i += 1
    print("Total arguments:", argc)
