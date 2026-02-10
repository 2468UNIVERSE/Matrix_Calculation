import streamlit as st
import numpy as np

class MatrixInput:
    def __init__(self, name):
        self.name = name

    def get_dimensions(self):
        rows = st.number_input(
            f"Rows in Matrix {self.name}",
            min_value=1,
            step=1,
            key=f"{self.name}_rows"
        )
        cols = st.number_input(
            f"Columns in Matrix {self.name}",
            min_value=1,
            step=1,
            key=f"{self.name}_cols"
        )
        return rows, cols

    def get_matrix(self, rows, cols):
        st.subheader(f"Matrix {self.name}")
        matrix = []

        for i in range(rows):
            row = []
            columns = st.columns(cols)
            for j in range(cols):
                value = columns[j].number_input(
                    f"{self.name}[{i+1},{j+1}]",
                    value=0.0,
                    key=f"{self.name}_{i}_{j}"
                )
                row.append(value)
            matrix.append(row)

        return np.array(matrix)


class MatrixOperations:
    @staticmethod
    def add(A, B):
        return A + B

    @staticmethod
    def subtract(A, B):
        return A - B

    @staticmethod
    def multiply(A, B):
        return np.dot(A, B)

    @staticmethod
    def transpose(A):
        return A.T

    @staticmethod
    def determinant(A):
        return np.linalg.det(A)


class MatrixApp:
    def __init__(self):
        st.set_page_config(page_title="Matrix Operations Tool", layout="centered")
        st.title("Matrix Operations Tool")
        st.write("Interactive matrix operations using NumPy and OOP design.")

        self.matrix_a = MatrixInput("A")
        self.matrix_b = MatrixInput("B")

    def run(self):
        rows_a, cols_a = self.matrix_a.get_dimensions()
        rows_b, cols_b = self.matrix_b.get_dimensions()

        if rows_a > 0 and cols_a > 0 and rows_b > 0 and cols_b > 0:
            A = self.matrix_a.get_matrix(rows_a, cols_a)
            B = self.matrix_b.get_matrix(rows_b, cols_b)

            operation = st.selectbox(
                "Select an operation",
                [
                    "Addition (A + B)",
                    "Subtraction (A - B)",
                    "Multiplication (A × B)",
                    "Transpose of A",
                    "Determinant of A"
                ]
            )

            if st.button("Compute"):
                self.compute_result(operation, A, B)

    def compute_result(self, operation, A, B):
        try:
            if operation == "Addition (A + B)":
                if A.shape != B.shape:
                    st.error("Matrices must have the same dimensions.")
                else:
                    result = MatrixOperations.add(A, B)
                    st.dataframe(result)

            elif operation == "Subtraction (A - B)":
                if A.shape != B.shape:
                    st.error("Matrices must have the same dimensions.")
                else:
                    result = MatrixOperations.subtract(A, B)
                    st.dataframe(result)

            elif operation == "Multiplication (A × B)":
                if A.shape[1] != B.shape[0]:
                    st.error("Invalid dimensions for matrix multiplication.")
                else:
                    result = MatrixOperations.multiply(A, B)
                    st.dataframe(result)

            elif operation == "Transpose of A":
                result = MatrixOperations.transpose(A)
                st.dataframe(result)

            elif operation == "Determinant of A":
                if A.shape[0] != A.shape[1]:
                    st.error("Determinant requires a square matrix.")
                else:
                    det = MatrixOperations.determinant(A)
                    st.write(det)

        except Exception as e:
            st.error(f"Error: {e}")


if __name__ == "__main__":
    app = MatrixApp()
    app.run()
