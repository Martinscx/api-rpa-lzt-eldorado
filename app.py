import requests
import json
from config import OPENAI_API_KEY
from database import inicializar_banco, salvar_vinculo

def obter_anuncio_lzt(id_anuncio):
    """Simula a requisição GET para a API da LZT."""
    print(f"\n[1] Buscando anúncio {id_anuncio} na API da LZT...")
    # Aqui entraria o requests.get("URL_DA_API/id_anuncio", headers=...)
    
    # Dados mockados simulando o retorno em JSON da LZT
    dados_lzt = {
        "id": id_anuncio,
        "titulo_original": "Conta Fortnite antiga 45 skins com Mako e V-bucks",
        "skins_count": 45,
        "vbucks": 1200,
        "nivel": 150,
        "descricao_original": "Conta pessoal criada na Season 2. Tem a skin mako e várias picaretas raras. Login direto pela Epic."
    }
    return dados_lzt

def otimizar_com_ia(dados_conta):
    """Envia os dados brutas para a API da OpenAI gerar um anúncio comercial."""
    print("[2] Enviando dados para a Inteligência Artificial otimizar...")
    
    # Se você tiver uma chave válida da OpenAI cadastrada no config, esse bloco funciona real:
    if "sua_chave" not in OPENAI_API_KEY:
        url = "https://api.openai.com/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {OPENAI_API_KEY}",
            "Content-Type": "application/json"
        }
        
        prompt = f"""
        Você é um vendedor especialista em jogos. Transforme os dados desta conta de Fortnite em um anúncio otimizado para a plataforma Eldorado.gg.
        Gere um formato JSON com as chaves: 'titulo_otimizado', 'descricao_comercial' e 'destaques'.
        
        Dados da conta:
        Título: {dados_conta['titulo_original']}
        Skins: {dados_conta['skins_count']}
        V-Bucks: {dados_conta['vbucks']}
        Nível: {dados_conta['nivel']}
        Info extra: {dados_conta['descricao_original']}
        """
        
        payload = {
            "model": "gpt-4o-mini",
            "messages": [{"role": "user", "content": prompt}],
            "response_format": { "type": "json_object" }
        }
        
        try:
            response = requests.post(url, headers=headers, json=payload)
            resultado = response.json()
            return json.loads(resultado['choices'][0]['message']['content'])
        except Exception as e:
            print(f"Erro na chamada da IA (usando resposta padrão): {e}")

    # Retorno padrão de contingência caso esteja sem chave de API ativa
    return {
        "titulo_otimizado": f"🔥 [RARE] Fortnite Account | {dados_conta['skins_count']} Skins | Mako Glider | {dados_conta['vbucks']} V-Bucks",
        "descricao_comercial": f"Exclusive Fortnite account level {dados_conta['nivel']}. High quality skins and rare items guaranteed.",
        "destaques": "Mako Glider, OG Account, Full Access"
    }

def publicar_na_eldorado(dados_finais):
    """Simula a requisição POST para a Seller API da Eldorado.gg."""
    print("[3] Convertendo atributos e enviando para a Eldorado.gg via Seller API...")
    # Aqui entraria o requests.post("URL_ELDORADO/anuncios", json=dados_finais, headers=...)
    
    # Simulando que a Eldorado aceitou o anúncio e gerou o ID 998855
    id_gerado_eldorado = "ELD-998855"
    print(f" Anúncio criado com sucesso na Eldorado! ID gerado: {id_gerado_eldorado}")
    return id_gerado_eldorado

def executar_integracao(id_anuncio_lzt):
    """Executa o fluxo completo do robô (RPA)."""
    # 1. Busca na origem
    conta_lzt = obter_anuncio_lzt(id_anuncio_lzt)
    
    # 2. Processa com Inteligência Artificial
    conteudo_ia = otimizar_com_ia(conta_lzt)
    
    # 3. Une os dados estruturados para a Eldorado
    dados_para_publicar = {
        "title": conteudo_ia["titulo_otimizado"],
        "description": conteudo_ia["descricao_comercial"],
        "price": 150.00, # Lógica de precificação futura
        "stock": 1,
        "features": conteudo_ia["destaques"]
    }
    
    # 4. Publica no destino
    id_eldorado = publicar_na_eldorado(dados_para_publicar)
    
    # 5. Salva o vínculo no banco SQL para futuras atualizações
    salvar_vinculo(id_anuncio_lzt, id_eldorado)

if __name__ == "__main__":
    # Inicializa o banco de dados SQL
    inicializar_banco()
    
    # Executa o bot passando um ID de anúncio fictício da LZT
    executar_integracao("LZT-12345")