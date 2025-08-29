"""
View - Interface do usuário do conversor de imagens
"""

import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

class ConversorView:
    """Responsável pela interface do usuário"""
    
    def __init__(self, controller):
        self.controller = controller
        self.root = tk.Tk()
        self.setup_ui()
    
    def setup_ui(self):
        """Configura a interface do usuário"""
        self.root.title("Conversor de Imagens para JPG")
        self.root.geometry("700x600")
        self.root.minsize(600, 500)
        
        self.create_widgets()
        self.create_menu()
    
    def create_widgets(self):
        """Cria os widgets da interface"""
        # Frame principal
        main_frame = tk.Frame(self.root, padx=10, pady=10)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        self.create_header(main_frame)
        
        # Frame para seleção de arquivos
        self.create_file_selection_frame(main_frame)
        
        # Frame para destino
        self.create_destination_frame(main_frame)
        
        # Botão de conversão
        self.create_convert_button(main_frame)
        
        # Barra de status
        self.status_var = tk.StringVar(value="Pronto")
        status_bar = tk.Label(self.root, textvariable=self.status_var, bd=1, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def create_header(self, parent):
        """Cria o cabeçalho da aplicação"""
        titulo = tk.Label(parent, text="Conversor de Imagens para JPG", 
                         font=("Arial", 16, "bold"))
        titulo.pack(pady=(0, 10))
        
        subtitulo = tk.Label(parent, text="Converte arquivos .jfif e .jpeg para .jpg", 
                           font=("Arial", 10), fg="gray")
        subtitulo.pack(pady=(0, 20))
    
    def create_file_selection_frame(self, parent):
        """Cria o frame de seleção de arquivos"""
        frame_arquivos = tk.LabelFrame(parent, text="Arquivos para converter", padx=10, pady=10)
        frame_arquivos.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Botões superiores
        frame_botoes_top = tk.Frame(frame_arquivos)
        frame_botoes_top.pack(fill=tk.X, pady=(0, 10))
        
        self.btn_selecionar = tk.Button(frame_botoes_top, text="Selecionar Arquivos", 
                                      command=self.controller.selecionar_arquivos, 
                                      bg="#2196F3", fg="white")
        self.btn_selecionar.pack(side=tk.LEFT, padx=(0, 5))
        
        self.btn_remover = tk.Button(frame_botoes_top, text="Remover Selecionado", 
                                    command=self.controller.remover_arquivo, 
                                    bg="#FF9800", fg="white")
        self.btn_remover.pack(side=tk.LEFT, padx=(0, 5))
        
        self.btn_limpar = tk.Button(frame_botoes_top, text="Limpar Tudo", 
                                   command=self.controller.limpar_tudo, 
                                   bg="#F44336", fg="white")
        self.btn_limpar.pack(side=tk.LEFT)
        
        # Lista de arquivos
        self.create_file_list(frame_arquivos)
        
        # Status
        self.label_status = tk.Label(frame_arquivos, text="Nenhum arquivo selecionado", 
                                   fg="blue", font=("Arial", 9))
        self.label_status.pack(pady=(5, 0))
    
    def create_file_list(self, parent):
        """Cria a lista de arquivos"""
        frame_lista = tk.Frame(parent)
        frame_lista.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbars
        scrollbar_y = tk.Scrollbar(frame_lista)
        scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        scrollbar_x = tk.Scrollbar(frame_lista, orient="horizontal")
        scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Treeview
        self.tree = ttk.Treeview(frame_lista, 
                                columns=("Nº", "Nome", "Extensão", "Caminho"), 
                                show="headings",
                                yscrollcommand=scrollbar_y.set,
                                xscrollcommand=scrollbar_x.set)
        
        scrollbar_y.config(command=self.tree.yview)
        scrollbar_x.config(command=self.tree.xview)
        
        self.tree.heading("Nº", text="Nº")
        self.tree.heading("Nome", text="Nome do Arquivo")
        self.tree.heading("Extensão", text="Extensão")
        self.tree.heading("Caminho", text="Caminho Completo")
        
        self.tree.column("Nº", width=50, anchor="center")
        self.tree.column("Nome", width=200, anchor="w")
        self.tree.column("Extensão", width=100, anchor="center")
        self.tree.column("Caminho", width=300, anchor="w")
        
        self.tree.pack(fill=tk.BOTH, expand=True)
    
    def create_destination_frame(self, parent):
        """Cria o frame de seleção de destino"""
        frame_destino = tk.LabelFrame(parent, text="Destino", padx=10, pady=10)
        frame_destino.pack(fill=tk.X, pady=(0, 10))
        
        frame_destino_interno = tk.Frame(frame_destino)
        frame_destino_interno.pack(fill=tk.X)
        
        tk.Label(frame_destino_interno, text="Pasta de destino:", width=15, anchor="w").pack(side=tk.LEFT)
        
        self.pasta_destino_var = tk.StringVar()
        tk.Entry(frame_destino_interno, textvariable=self.pasta_destino_var).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(5, 5))
        
        self.btn_destino = tk.Button(frame_destino_interno, text="Procurar", 
                                    command=self.controller.selecionar_pasta_destino, width=10)
        self.btn_destino.pack(side=tk.RIGHT)
    
    def create_convert_button(self, parent):
        """Cria o botão de conversão"""
        self.btn_converter = tk.Button(parent, text="Converter Arquivos", 
                                      command=self.controller.converter, 
                                      bg="#4CAF50", fg="white", 
                                      font=("Arial", 12, "bold"),
                                      height=2)
        self.btn_converter.pack(fill=tk.X, pady=(0, 10))
    
    def create_menu(self):
        """Cria o menu da aplicação"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # Menu Arquivo
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Arquivo", menu=file_menu)
        file_menu.add_command(label="Selecionar Arquivos", command=self.controller.selecionar_arquivos)
        file_menu.add_command(label="Selecionar Pasta de Destino", command=self.controller.selecionar_pasta_destino)
        file_menu.add_separator()
        file_menu.add_command(label="Sair", command=self.root.quit)
        
        # Menu Ajuda
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Ajuda", menu=help_menu)
        help_menu.add_command(label="Sobre", command=self.show_about)
    
    def show_about(self):
        """Mostra informações sobre o aplicativo"""
        messagebox.showinfo("Sobre", "Conversor de Imagens para JPG\nVersão 1.0\n\nConverte arquivos .jfif e .jpeg para .jpg")
    
    def update_file_list(self, arquivos_selecionados):
        """Atualiza a lista de arquivos na interface"""
        # Limpa a lista atual
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Adiciona os arquivos selecionados
        for i, caminho in enumerate(arquivos_selecionados, 1):
            nome_arquivo = os.path.basename(caminho)
            extensao = os.path.splitext(nome_arquivo)[1]
            self.tree.insert("", "end", values=(i, nome_arquivo, extensao, caminho))
    
    def update_status(self, message):
        """Atualiza a barra de status"""
        self.status_var.set(message)
        self.root.update_idletasks()
    
    def show_message(self, title, message, msg_type="info"):
        """Mostra mensagens para o usuário"""
        if msg_type == "error":
            messagebox.showerror(title, message)
        elif msg_type == "warning":
            messagebox.showwarning(title, message)
        else:
            messagebox.showinfo(title, message)
    
    def ask_confirmation(self, message):
        """Pergunta de confirmação"""
        return messagebox.askyesno("Confirmar", message)
    
    def mainloop(self):
        """Inicia o loop principal da interface"""
        self.root.mainloop()