import tkinter as tk

# Funções para a calculadora
def adicionar_numero(numero):
    entrada.insert(tk.END, str(numero))

def adicionar_operador(op):
    entrada.insert(tk.END, op)

def calcular():
    try:
        expressao = entrada.get()
        resultado = eval(expressao)  # transforma string em operação
        entrada.delete(0, tk.END)
        entrada.insert(0, str(resultado))
    except ZeroDivisionError:
        entrada.delete(0, tk.END)
        entrada.insert(0, "Erro: divisão por 0")
    except:
        entrada.delete(0, tk.END)
        entrada.insert(0, "Erro")

def limpar():
    entrada.delete(0, tk.END)

# Criando a janela principal
janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("300x400")

# Entrada (tela da calculadora)
entrada = tk.Entry(janela, width=16, font=('Arial', 24), borderwidth=2, relief='ridge')
entrada.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# Botões de números
numeros = [
    (1, 1, 0), (2, 1, 1), (3, 1, 2),
    (4, 2, 0), (5, 2, 1), (6, 2, 2),
    (7, 3, 0), (8, 3, 1), (9, 3, 2),
    (0, 4, 1)
]

for (num, row, col) in numeros:
    tk.Button(janela, text=str(num), padx=20, pady=20, command=lambda n=num: adicionar_numero(n)).grid(row=row, column=col)

# Botões de operações
operadores = [
    ("+", 1, 3), ("-", 2, 3), ("*", 3, 3), ("/", 4, 3)
]

for (op, row, col) in operadores:
    tk.Button(janela, text=op, padx=20, pady=20, command=lambda o=op: adicionar_operador(o)).grid(row=row, column=col)

# Botões especiais
tk.Button(janela, text="=", padx=20, pady=20, command=calcular).grid(row=4, column=2)
tk.Button(janela, text="C", padx=20, pady=20, command=limpar).grid(row=4, column=0)

# Rodar a janela
janela.mainloop()