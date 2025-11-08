"""
Script para inicializar o banco de dados
"""
import sys
from pathlib import Path

# Adicionar o diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent))

from app.database import init_db

if __name__ == "__main__":
    print("Inicializando banco de dados...")
    init_db()
    print("Banco de dados inicializado com sucesso!")
