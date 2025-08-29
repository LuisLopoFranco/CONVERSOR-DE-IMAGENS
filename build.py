#!/usr/bin/env python3
"""
Script para criar executável do conversor de imagens
"""

import os
import subprocess
import sys
import shutil

def install_requirements():
    """Instala as dependências necessárias"""
    print("Instalando dependências...")
    subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller", "Pillow"])

def create_executable():
    """Cria o executável usando PyInstaller"""
    print("Criando executável...")
    
    # Comando PyInstaller
    cmd = [
        "pyinstaller",
        "--onefile",           # Arquivo único
        "--noconsole",         # Sem console
        "--name=conversor_imagens",  # Nome do executável
        "--clean",             # Limpa builds anteriores
        "main.py"
    ]
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("Executável criado com sucesso!")
        print(f"Arquivo disponível em: dist/conversor_imagens.exe")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Erro ao criar executável: {e}")
        print(f"Output: {e.output}")
        return False

def main():
    """Função principal"""
    print("=== Build do Conversor de Imagens ===")
    
    # Verifica se está no diretório correto
    if not os.path.exists("main.py"):
        print("Erro: main.py não encontrado. Execute este script na raiz do projeto.")
        return
    
    # Instala dependências
    install_requirements()
    
    # Cria executável
    if create_executable():
        print("\n✅ Build concluído com sucesso!")
        print("📁 Executável disponível na pasta 'dist/'")
    else:
        print("\n❌ Falha no build!")

if __name__ == "__main__":
    main()