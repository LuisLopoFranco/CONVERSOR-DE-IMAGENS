"""
CONVERSOR DE IMAGENS PARA JPG
PONTO DE ENTRADA DA APLICAÇÃO
"""
from src.controller.conversor_controller import ConversorController
def main():
    """FUNÇÃO PRINCIPAL"""
    app = ConversorController()
    app.run()

if __name__ == "__main__":
    main()
