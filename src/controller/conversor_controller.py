"""
Controller - Coordenação do conversor de imagens
"""

import os
import threading
from tkinter import filedialog
from src.model.conversor_model import ConversorModel
from src.view.conversor_view import ConversorView

class ConversorController:
    """Responsável por coordenar a interação entre Model e View"""
    
    def __init__(self):
        self.model = ConversorModel()
        self.view = ConversorView(self)
        self.arquivos_selecionados = []
    
    def selecionar_arquivos(self):
        """Seleciona arquivos para conversão"""
        arquivos = filedialog.askopenfilenames(
            title="Selecione os arquivos para converter",
            filetypes=[
                ("Imagens JFIF/JPEG", "*.jfif *.jpeg *.JFIF *.JPEG"),
                ("Todos os arquivos", "*.*")
            ]
        )
        
        if arquivos:
            # Filtra apenas arquivos válidos
            arquivos_validos = [arq for arq in arquivos if self.model.validar_arquivo(arq)]
            
            if len(arquivos_validos) != len(arquivos):
                diferenca = len(arquivos) - len(arquivos_validos)
                self.view.show_message("Aviso", 
                                     f"{diferenca} arquivo(s) ignorado(s) por não serem do tipo suportado.",
                                     "warning")
            
            self.arquivos_selecionados.extend(arquivos_validos)
            self.atualizar_interface()
    
    def remover_arquivo(self):
        """Remove arquivos selecionados da lista"""
        selecionados = self.view.tree.selection()
        if not selecionados:
            self.view.show_message("Aviso", "Selecione um arquivo para remover!", "warning")
            return
        
        # Obtém os índices dos itens selecionados
        indices_remover = []
        for item in selecionados:
            valores = self.view.tree.item(item)['values']
            indice = int(valores[0]) - 1
            indices_remover.append(indice)
        
        # Remove em ordem reversa para não afetar os índices
        indices_remover.sort(reverse=True)
        for indice in indices_remover:
            if 0 <= indice < len(self.arquivos_selecionados):
                del self.arquivos_selecionados[indice]
        
        self.atualizar_interface()
    
    def limpar_tudo(self):
        """Limpa toda a seleção"""
        self.arquivos_selecionados = []
        self.atualizar_interface()
        self.view.pasta_destino_var.set("")
    
    def selecionar_pasta_destino(self):
        """Seleciona a pasta de destino"""
        pasta = filedialog.askdirectory(title="Selecione a pasta de destino")
        if pasta:
            self.view.pasta_destino_var.set(pasta)
    
    def converter(self):
        """Inicia a conversão dos arquivos"""
        if not self.arquivos_selecionados:
            self.view.show_message("Aviso", "Selecione pelo menos um arquivo para converter!", "warning")
            return
        
        pasta_destino = self.view.pasta_destino_var.get()
        if not pasta_destino:
            self.view.show_message("Aviso", "Selecione a pasta de destino!", "warning")
            return
        
        # Pergunta de confirmação
        resposta = self.view.ask_confirmation(
            f"Deseja converter {len(self.arquivos_selecionados)} arquivo(s) para JPG?"
        )
        if not resposta:
            return
        
        # Inicia a conversão em thread separada para não travar a interface
        thread = threading.Thread(target=self._converter_em_background, 
                                args=(self.arquivos_selecionados.copy(), pasta_destino))
        thread.daemon = True
        thread.start()
    
    def _converter_em_background(self, arquivos, pasta_destino):
        """Realiza a conversão em background"""
        try:
            # Desabilita os botões durante a conversão
            self._habilitar_interface(False)
            self.view.update_status("Convertendo arquivos...")
            
            # Realiza a conversão
            sucesso, erros, erro_msg = self.model.converter_arquivos_para_jpg(arquivos, pasta_destino)
            
            # Reabilita os botões
            self._habilitar_interface(True)
            self.view.update_status("Pronto")
            
            if erro_msg:
                self.view.show_message("Erro", erro_msg, "error")
                return
            
            # Mensagem de conclusão
            mensagem = f"Conversão concluída!\n\n"
            mensagem += f"✓ Arquivos convertidos: {sucesso}\n"
            mensagem += f"✗ Erros encontrados: {erros}"
            
            self.view.show_message("Concluído", mensagem)
            
        except Exception as e:
            # Reabilita os botões em caso de erro
            self._habilitar_interface(True)
            self.view.update_status("Pronto")
            self.view.show_message("Erro", f"Ocorreu um erro:\n{str(e)}", "error")
    
    def _habilitar_interface(self, habilitar):
        """Habilita/desabilita os elementos da interface"""
        estado = "normal" if habilitar else "disabled"
        
        self.view.btn_selecionar.config(state=estado)
        self.view.btn_remover.config(state=estado)
        self.view.btn_limpar.config(state=estado)
        self.view.btn_converter.config(state=estado)
        self.view.btn_destino.config(state=estado)
    
    def atualizar_interface(self):
        """Atualiza a interface com os dados atuais"""
        self.view.update_file_list(self.arquivos_selecionados)
        self.view.label_status.config(
            text=f"{len(self.arquivos_selecionados)} arquivo(s) selecionado(s)"
        )
    
    def run(self):
        """Inicia a aplicação"""
        self.view.mainloop()