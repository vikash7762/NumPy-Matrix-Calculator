import numpy as np

def create_matrix(rows, cols):
    """
    Prompts the user to enter elements for a matrix and returns a NumPy array.
    """
    matrix = []
    for i in range(rows):
        while True:
            try:
                row_str = input(f"Enter {cols} elements for row {i + 1} separated by spaces: ")
                row = list(map(int, row_str.split()))
                if len(row) != cols:
                    print(f"Please enter exactly {cols} elements.")
                    continue
                matrix.append(row)
                break
            except ValueError:
                print("Invalid input. Please enter integers only.")
    return np.array(matrix)

def add_matrices():
    """Performs matrix addition."""
    try:
        print("\n--- Matrix Addition ---")
        rows = int(input("Enter number of rows: "))
        cols = int(input("Enter number of columns: "))

        print("Enter elements for the first matrix:")
        matrix1 = create_matrix(rows, cols)

        print("Enter elements for the second matrix:")
        matrix2 = create_matrix(rows, cols)

        sum_matrix = matrix1 + matrix2
        print("\nResult of addition:")
        print(sum_matrix)
    except ValueError:
        print("Invalid input for dimensions. Please enter integers.")

def subtract_matrices():
    """Performs matrix subtraction."""
    try:
        print("\n--- Matrix Subtraction ---")
        rows = int(input("Enter number of rows: "))
        cols = int(input("Enter number of columns: "))

        print("Enter elements for the first matrix:")
        matrix1 = create_matrix(rows, cols)

        print("Enter elements for the second matrix:")
        matrix2 = create_matrix(rows, cols)

        diff_matrix = matrix1 - matrix2
        print("\nResult of subtraction:")
        print(diff_matrix)
    except ValueError:
        print("Invalid input for dimensions. Please enter integers.")

def multiply_matrices():
    """Performs matrix dot product."""
    try:
        print("\n--- Matrix Multiplication (Dot Product) ---")
        rows1 = int(input("Enter number of rows for Matrix 1: "))
        cols1 = int(input("Enter number of columns for Matrix 1: "))
        matrix1 = create_matrix(rows1, cols1)

        rows2 = int(input("Enter number of rows for Matrix 2: "))
        cols2 = int(input("Enter number of columns for Matrix 2: "))
        
        if cols1 != rows2:
            print("\nError: The number of columns of the first matrix must equal the number of rows of the second matrix.")
            return

        matrix2 = create_matrix(rows2, cols2)

        product_matrix = matrix1 @ matrix2
        print("\nResult of multiplication:")
        print(product_matrix)
    except ValueError:
        print("Invalid input for dimensions. Please enter integers.")

def transpose_matrix():
    """Performs matrix transposition."""
    try:
        print("\n--- Matrix Transposition ---")
        rows = int(input("Enter number of rows: "))
        cols = int(input("Enter number of columns: "))
        matrix = create_matrix(rows, cols)

        transposed_matrix = matrix.T
        print("\nOriginal Matrix:")
        print(matrix)
        print("\nTransposed Matrix:")
        print(transposed_matrix)
    except ValueError:
        print("Invalid input for dimensions. Please enter integers.")

def handle_choice(choice):
    """Routes the user's choice to the correct function."""
    if choice == '1':
        add_matrices()
    elif choice == '2':
        subtract_matrices()
    elif choice == '3':
        multiply_matrices()
    elif choice == '4':
        transpose_matrix()
    else:
        print("Invalid choice. Please try again.")

def main_menu():
    """Displays the main menu and handles user interaction."""
    while True:
        print("\n--- NumPy Matrix Operations ---")
        print("1. Add two matrices")
        print("2. Subtract two matrices")
        print("3. Multiply two matrices (Dot Product)")
        print("4. Transpose a matrix")
        print("5. Exit")
        choice = input("Enter your choice: ")
        
        if choice == '5':
            print("Exiting program. Goodbye!")
            break
        
        handle_choice(choice)

if __name__ == "__main__":
    main_menu()