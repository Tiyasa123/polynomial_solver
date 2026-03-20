# Polynomial Solver with Graphing

A Python based desktop application built using Tkinter that allows users to solve polynomial equations, extract equations from images using OCR, and visualize them through graphs

## Features

### 🔹 1. Polynomial Input (Text-Based)
- Users can manually enter polynomial equations in a text box.
- Supports expressions such as:
  - `2x^3 + 5x^2 - 4x - 3`
- Automatically converts user-friendly syntax (`^`) into Python-compatible format (`**`).

### 🔹 2. Image-Based Equation Recognition (OCR)
- Upload an image containing a mathematical equation.
- Uses Pix2Tex (LaTeX OCR) to extract the equation.
- Converts LaTeX-style expressions into a format usable by SymPy.
- Enables solving equations directly from handwritten or printed input.

### 🔹 3. Automatic Equation Processing
- Handles implicit multiplication:
  - `2x → 2*x`
- Converts exponent formats:
  - `x^2 → x**2`
  - `x^{3} → x**3`
- Validates input using regular expressions to prevent invalid expressions.

### 🔹 4. Polynomial Solver (SymPy Integration)
- Expands and simplifies the input expression.
- Detects the variable automatically (`x` or `y`).
- Solves for roots using symbolic computation.
- Displays solutions in a mathematically formatted (pretty) output.

### 🔹 5. Graph Visualization (Matplotlib)
- Generates graphs of the polynomial function.
- Supports:
  - Standard functions: `y = f(x)`
  - Sideways graphs when using `y` as variable
- Displays:
  - Coordinate axes
  - Grid for readability
- Helps visually verify roots and behavior of the function.

### 🔹 6. Error Handling & User Feedback
- Detects invalid inputs and shows a popup with:
  - Proper format instructions
  - Example equations
- Provides a retry option that clears the input field.
- Ensures the polynomial contains only one variable.

### 🔹 7. Dual Input Modes
- Text input for quick equations
- Image upload for OCR-based solving

## Tech Stack
- **Python**
- **Tkinter** – GUI development
- **SymPy** – symbolic mathematics
- **Matplotlib** – graph plotting
- **NumPy** – numerical computations
- **Pillow (PIL)** – image handling
- **Pix2Tex** – LaTeX OCR for equation recognition
