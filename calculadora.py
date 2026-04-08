import tkinter as tk
from tkinter import messagebox
import math

class Calculadora:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora Científica")
        self.root.geometry("400x550")
        self.root.resizable(False, False)
        
        # Variable para almacenar la expresión
        self.expression = ""
        
        # Campo de texto para mostrar la expresión
        self.text_input = tk.StringVar()
        
        # Crear el marco de entrada
        self.create_display_frame()
        
        # Crear los botones
        self.create_buttons()
        
    def create_display_frame(self):
        # Frame para la pantalla
        display_frame = tk.Frame(self.root, height=100)
        display_frame.pack(expand=True, fill="both")
        
        # Pantalla de la calculadora
        self.display = tk.Entry(display_frame, 
                                font=('Arial', 20),
                                textvariable=self.text_input,
                                justify='right',
                                bd=10,
                                relief=tk.GROOVE)
        self.display.pack(expand=True, fill="both", padx=10, pady=10)
        
    def create_buttons(self):
        # Frame para los botones
        button_frame = tk.Frame(self.root)
        button_frame.pack(expand=True, fill="both")
        
        # Configuración de los botones
        buttons = [
            ('7', 0, 0), ('8', 0, 1), ('9', 0, 2), ('/', 0, 3),
            ('4', 1, 0), ('5', 1, 1), ('6', 1, 2), ('*', 1, 3),
            ('1', 2, 0), ('2', 2, 1), ('3', 2, 2), ('-', 2, 3),
            ('0', 3, 0), ('.', 3, 1), ('=', 3, 2), ('+', 3, 3),
            ('C', 4, 0), ('⌫', 4, 1), ('√', 4, 2), ('^', 4, 3),
            ('(', 5, 0), (')', 5, 1), ('π', 5, 2), ('e', 5, 3)
        ]
        
        # Crear y posicionar los botones
        for (text, row, col) in buttons:
            self.create_button(button_frame, text, row, col)
    
    def create_button(self, parent, text, row, col):
        # Estilo de botones
        button_style = {
            'font': ('Arial', 14, 'bold'),
            'bd': 3,
            'relief': tk.RAISED,
            'bg': '#f0f0f0',
            'activebackground': '#d9d9d9'
        }
        
        # Botones especiales con colores diferentes
        if text in ['=', 'C', '⌫']:
            button_style['bg'] = '#ff9999'
        elif text in ['+', '-', '*', '/', '^', '√']:
            button_style['bg'] = '#99ccff'
        elif text in ['(', ')', 'π', 'e']:
            button_style['bg'] = '#ccffcc'
        
        button = tk.Button(parent, text=text, command=lambda: self.button_click(text), **button_style)
        button.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
        
        # Configurar el grid para que los botones se expandan
        parent.grid_rowconfigure(row, weight=1)
        parent.grid_columnconfigure(col, weight=1)
    
    def button_click(self, value):
        if value == '=':
            self.calculate()
        elif value == 'C':
            self.clear()
        elif value == '⌫':
            self.backspace()
        elif value == '√':
            self.square_root()
        elif value == '^':
            self.expression += '**'
            self.update_display()
        elif value == 'π':
            self.expression += str(math.pi)
            self.update_display()
        elif value == 'e':
            self.expression += str(math.e)
            self.update_display()
        else:
            self.expression += str(value)
            self.update_display()
    
    def calculate(self):
        try:
            # Evaluar la expresión
            result = eval(self.expression)
            self.expression = str(result)
            self.update_display()
        except ZeroDivisionError:
            messagebox.showerror("Error", "No se puede dividir por cero")
            self.clear()
        except Exception as e:
            messagebox.showerror("Error", f"Expresión inválida: {str(e)}")
            self.clear()
    
    def clear(self):
        self.expression = ""
        self.update_display()
    
    def backspace(self):
        self.expression = self.expression[:-1]
        self.update_display()
    
    def square_root(self):
        try:
            # Intentar calcular la raíz cuadrada de la expresión actual
            result = math.sqrt(eval(self.expression))
            self.expression = str(result)
            self.update_display()
        except:
            self.expression += 'math.sqrt('
            self.update_display()
    
    def update_display(self):
        self.text_input.set(self.expression)

# Función principal para ejecutar la calculadora
def main():
    root = tk.Tk()
    calc = Calculadora(root)
    root.mainloop()

if __name__ == "__main__":
    main()