# Matrix_Calculation
## major steps that is performed in this project:

1. `import streamlit as st` and `import numpy as np` load Streamlit for UI and NumPy for matrix computation.
2. `class MatrixInput` defines a blueprint to handle matrix dimension and value input.
3. `__init__(self, name)` initializes the object and stores the matrix name (`A` or `B`).
4. `st.number_input()` collects rows, columns, and matrix elements interactively from the user.
5. `np.array()` converts the user-entered values into a NumPy matrix.
6. `class MatrixOperations` groups mathematical logic using `@staticmethod` for reusable operations.
7. Methods like `add`, `subtract`, `multiply`, `transpose`, and `determinant` perform NumPy operations.
8. `class MatrixApp` manages the application flow and Streamlit layout.
9. `st.selectbox()` and `st.button()` control user interaction and operation selection.
10. `if __name__ == "__main__":` ensures the app runs only when the script is executed directly.
