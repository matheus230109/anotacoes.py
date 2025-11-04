import tkinter as tk
from tkinter import filedialog, messagebox

# Cria a janela principal
janela = tk.Tk()
janela.title("Bloco de Notas Simples")
janela.geometry("600x400")

# Área de texto
texto = tk.Text(janela, wrap="word")
texto.pack(expand=True, fill="both")

# Função para abrir arquivo
def abrir_arquivo():
    caminho = filedialog.askopenfilename(defaultextension=".txt",
                                         filetypes=[("Arquivos de Texto", "*.txt"),
                                                    ("Todos os Arquivos", "*.*")])
    if caminho:
        try:
            with open(caminho, "r", encoding="utf-8") as arquivo:
                conteudo = arquivo.read()
                texto.delete(1.0, tk.END)
                texto.insert(tk.END, conteudo)
        except Exception as e:
            messagebox.showerror("Erro", f"Não foi possível abrir o arquivo: {e}")

# Função para salvar arquivo
def salvar_arquivo():
    caminho = filedialog.asksaveasfilename(defaultextension=".txt",
                                           filetypes=[("Arquivos de Texto", "*.txt"),
                                                      ("Todos os Arquivos", "*.*")])
    if caminho:
        try:
            conteudo = texto.get(1.0, tk.END)
            with open(caminho, "w", encoding="utf-8") as arquivo:
                arquivo.write(conteudo)
            messagebox.showinfo("Sucesso", "Arquivo salvo com sucesso!")
        except Exception as e:
            messagebox.showerror("Erro", f"Não foi possível salvar o arquivo: {e}")

# Menu
menu = tk.Menu(janela)
janela.config(menu=menu)

arquivo_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Arquivo", menu=arquivo_menu)
arquivo_menu.add_command(label="Abrir", command=abrir_arquivo)
arquivo_menu.add_command(label="Salvar", command=salvar_arquivo)
arquivo_menu.add_separator()
arquivo_menu.add_command(label="Sair", command=janela.quit)

# Inicia o programa
janela.mainloop()
