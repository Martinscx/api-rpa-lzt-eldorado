import os

# Em produção, use variáveis de ambiente. Para o Git, deixamos o modelo estruturado.
LZT_API_KEY = os.getenv("LZT_API_KEY", "sua_chave_lzt_aqui")
ELDORADO_API_KEY = os.getenv("ELDORADO_API_KEY", "sua_chave_eldorado_aqui")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "sua_chave_openai_aqui")

DB_NAME = "integrador_anuncios.db"