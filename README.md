# 🤖 Integrador Automático de Anúncios (RPA) - LZT para Eldorado.gg

Este é um sistema de automação (RPA) desenvolvido em **Python** focado na integração e sincronização de anúncios de contas de jogos entre as plataformas LZT e Eldorado.gg, utilizando **Inteligência Artificial** para otimização de conversão.

## 🎯 Funcionalidades do Projeto
- **Consumo de APIs REST:** Coleta automatizada de dados estruturados da API de origem.
- **Integração com OpenAI (GPT-4o-mini):** Processamento de linguagem natural para transformar dados técnicos em descrições comerciais otimizadas de alta conversão.
- **Tratamento de Dados:** Conversão dinâmica e mapeamento de atributos entre as exigências de ambas as plataformas.
- **Banco de Dados Relacional (SQL):** Armazenamento seguro do vínculo de IDs dos anúncios para permitir rotinas futuras de sincronização de estoque e preços.

## 🛠️ Tecnologias Utilizadas
- **Python 3**
- **SQLite** (Gerenciamento de banco de dados SQL)
- **Requests** (Manipulação e consumo de APIs HTTP)
- **OpenAI API** (Camada de IA e geração de conteúdo)

## 📁 Estrutura do Repositório
- `app.py`: Script principal contendo o fluxo de execução do robô (Extração, IA, Publicação).
- `database.py`: Estruturação da tabela SQL e persistência do mapeamento de IDs.
- `config.py`: Centralização segura de chaves de API e variáveis de ambiente.

## 💻 Demonstração de Execução
Ao executar o script principal, o sistema realiza o fluxo completo de integração e registra o sucesso da operação tanto no terminal quanto no banco de dados local:

```bash
C:\Users\mycac\Downloads\api-rpa-lzt-eldorado>python app.py

[1] Buscando anúncio LZT-12345 na API da LZT...
[2] Enviando dados para a Inteligência Artificial otimizar...
[3] Convertendo atributos e enviando para a Eldorado.gg via Seller API...
 Anúncio criado com sucesso na Eldorado! ID gerado: ELD-998855
[SQL] Vínculo salvo com sucesso: LZT LZT-12345 -> Eldorado ELD-998855