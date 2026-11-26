# Advanced Numeric Pattern Generator

print("ADVANCED NUMERIC PATTERN GENERATOR")
print("---------------------------------")

print("1. Increasing Number Triangle")
print("2. Repeated Number Triangle")
print("3. Decreasing Number Triangle")
print("4. Number Pyramid")

choice = int(input("Enter your pattern choice (1-4): "))
rows = int(input("Enter the number of rows (1-10): "))

if rows < 1 or rows > 10:
    print("Invalid number of rows. Enter between 1 and 10.")

elif choice == 1:
    print("\nIncreasing Number Triangle")

    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

elif choice == 2:
    print("\nRepeated Number Triangle")

    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(i, end=" ")
        print()

elif choice == 3:
    print("\nDecreasing Number Triangle")

    for i in range(rows, 0, -1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

elif choice == 4:
    print("\nNumber Pyramid")

    for i in range(1, rows + 1):
        for space in range(rows - i):
            print(" ", end="")

        for j in range(1, i + 1):
            print(j, end=" ")

        print()

else:
    print("Invalid pattern choice.")

print("\nPattern generation completed.")