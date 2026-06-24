import sqlite3
from config import DB_NAME

def inicializar_banco():
    """Cria a tabela de mapeamento se ela não existir."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vinculo_anuncios (
            id_lzt TEXT PRIMARY KEY,
            id_eldorado TEXT NOT NULL,
            data_sincronizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def salvar_vinculo(id_lzt, id_eldorado):
    """Salva a relação de IDs no banco de dados SQL."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT OR REPLACE INTO vinculo_anuncios (id_lzt, id_eldorado)
        VALUES (?, ?)
    ''', (id_lzt, id_eldorado))
    
    conn.commit()
    conn.close()
    print(f"[SQL] Vínculo salvo com sucesso: LZT {id_lzt} -> Eldorado {id_eldorado}")