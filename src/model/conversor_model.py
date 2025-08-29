"""
Model - Lógica de negócio do conversor de imagens
"""
import os
from PIL import Image
from typing import List, Tuple

class ConversorModel:
    """Responsável pela lógica de negócio e manipulação de dados"""
    @staticmethod
    def converter_arquivos_para_jpg(lista_arquivos: List[str], pasta_destino:str) -> Tuple[int, int, str]:
        """
        Converte uma lista de arquivos para JPG
        Retorna: (sucessos, erros, mensagem_erro)
        """
        if not lista_arquivos:
            return 0, 0, "Nenhum arquivo selecionado."
        
        # Cria a pasta de destino se não existir
        try:
            os.makedirs(pasta_destino, exist_ok=True)
        except Exception as erro:
            return 0, 0, f"Erro ao criar pasta de destino: {str(erro)}"
        
        contador_sucesso = 0
        contador_erros = 0
        
        for caminho_arquivo in lista_arquivos:
            try:
                # Obtém o nome do arquivo
                nome_arquivo = os.path.basename(caminho_arquivo)
                nome_arquivo_sem_ext = os.path.splitext(nome_arquivo)[0]
                caminho_destino = os.path.join(pasta_destino,nome_arquivo_sem_ext + ".jpg")
                
                # Abre e converte a imagem
                with Image.open(caminho_arquivo) as img:
                    if img.mode in ("RGBA", "P"):
                        img = img.convert("RGB")
                    img.save(caminho_destino, "JPEG", quality=95)
                
                contador_sucesso += 1
            except Exception as erro:
                print(f"Erro ao converter {caminho_arquivo}: {erro}")
                contador_erros += 1
        return contador_sucesso, contador_erros, ""
    @staticmethod
    def validar_arquivo(caminho_arquivo: str) -> bool:
         """Valida se o arquivo é um formato suportado"""
         extensoes_suportadas = {'.jfif', '.jpeg'}
         _,extensao =os.path.splitext(caminho_arquivo.lower())
         return extensao in extensoes_suportadas