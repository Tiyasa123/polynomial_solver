import tkinter as tk
from tkinter import filedialog
import re
from PIL import Image
from pix2tex.cli import LatexOCR
from sympy import sympify, solve, expand, pretty, lambdify, symbols
import numpy as np
import matplotlib.pyplot as plt


model = LatexOCR()
final_equation2 = None

def main():
    
    # creating the main window
    main_window = tk.Tk()
    main_window.geometry("900x500")
    main_window.configure(background = 'lightblue') 
    main_window.title("Polynomial Solver")

    # adds buttons amd texts on the main window
    label = tk.Label(main_window, text="Enter the polynomial you want to solve", font=('Arial', 18))
    label.pack(padx=20, pady=20)

    # taking user input
    myentry = tk.Text(main_window, width=45, height=2)
    myentry.pack(padx=10, pady=10)

    # function for solving the eq and returning roots
    def solving_polynomial(equation):
        expression = sympify(equation)
        expanded = expand(expression)
        variables = expanded.free_symbols
        if len(variables) != 1:
            return("Polynomial should contain only 1 variable F(x) = 0 or F(y) = 0")
        else:
            variables = list(variables)
            variable = variables[0]
            roots = solve(expanded, variable)
            return roots

    # for plotting graph
    def graph_plotting(equation):

        expr = sympify(equation)
        variables = list(expr.free_symbols)
        var = variables[0]
        f = lambdify(var, expr, 'numpy')
        vals = np.linspace(-10, 10, 400)
        outputs = f(vals)
        plt.figure()

        if str(var) == 'x':
            plt.plot(vals, outputs)
            plt.xlabel("x")
            plt.ylabel("f(x)")
        elif str(var) == 'y':
            plt.plot(outputs, vals)  
            plt.xlabel("f(y)")
            plt.ylabel("y")

        plt.axhline(0)
        plt.axvline(0)
        plt.grid()
        plt.title("Graph")
        plt.show()


    # refining the text input 
    def process():
        equation1 = myentry.get("1.0", "end-1c")
        if re.search(r"^[0-9xy+\-*/^()\s]+$", equation1, re.IGNORECASE):
            equation1 = equation1.replace("^", "**")
            equation1 = re.sub(r'(\d)([x-yX-Y])', r'\1*\2', equation1)
            solution = solving_polynomial(equation1)
            sol_screen = tk.Toplevel(main_window)
            sol_screen.title("Solution!")
            sol_screen.geometry("400x300")
            for i in range(len(solution)):
                pretty_solution = pretty(solution[i]) 
                label = tk.Label(sol_screen, text=pretty_solution, font=('Courier New', 16), justify="left")
                label.pack(pady=20)
            graph_plotting(equation1)    
        else:
            error_popup()    

    def error_popup():
        root = tk.Toplevel(main_window)
        root.title("Error")
        root.geometry("400x300")
        label1 = tk.Label(root, text="Invalid Input", font=('Arial', 18))
        label1.pack(padx=20, pady=20)
        label2 = tk.Label(root, text="eg: 2x^3 + 5x^2 - 4x - 3", font=('Arial', 18))
        label2.pack(padx=20, pady=20)
        label3 = tk.Label(root, text="Polynomial should contain only 1 variable F(x) = 0 or F(y) = 0", font=('Arial', 18))
        label3.pack(padx=20, pady=20)

        def close_popup():
            myentry.delete("1.0", tk.END)
            myentry.focus_set()
            root.destroy()

        retry_button = tk.Button(root, text="Retry", command=close_popup)
        retry_button.pack()     

    solve_text_button = tk.Button(main_window, text="Solve!", font=('Arial', 18), command=process)
    solve_text_button.pack(padx=10, pady=10)

    # 2nd part

    label = tk.Label(main_window, text="Or", font=('Arial', 18))
    label.pack(padx=10, pady=10)

    label = tk.Label(main_window, text="Upload the picture of the polynomial", font=('Arial', 18))
    label.pack(padx=10, pady=10)

    # lets user select an image from their device
    def upload_image():
        filename = filedialog.askopenfilename(title="Select an image") # filetypes=[("Image files", "*.png*.jpg*.jpeg")]
        read_equation(filename)

    # reads the equation from the image uploaded
    def read_equation(name):
        global final_equation2
        eq_img = Image.open(name)
        equation2 = model(eq_img)  
        equation2 = re.sub(r'(\d)([x-yX-Y])', r'\1*\2', equation2)
        final_equation2 = re.sub(r'\^\{(\d+)\}', r'**\1', equation2)

    def printing_sol():
        sol_screen = tk.Toplevel(main_window)
        sol_screen.title("Solution!")
        sol_screen.geometry("400x300")
        solution = solving_polynomial(final_equation2)
        for i in range(len(solution)):
                pretty_solution = pretty(solution[i]) 
                label = tk.Label(sol_screen, text=pretty_solution, font=('Courier New', 16), justify="left")
                label.pack(pady=20)
        graph_plotting(final_equation2)        

    upload_button = tk.Button(main_window, text="Select polynomial image", command=upload_image)
    upload_button.pack(padx=10, pady=10)

    solve_button = tk.Button(main_window, text="Solve!", font=('Arial', 18), command=printing_sol )
    solve_button.pack(padx=10, pady=10)


    main_window.mainloop()


if __name__ == "__main__":
    main()