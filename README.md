# Chatbot Atendimento API

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-API-green)
![LangChain](https://img.shields.io/badge/LangChain-RAG-purple)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

API de atendimento com RAG (Retrieval-Augmented Generation) construída com FastAPI, LangChain, OpenAI e ChromaDB. O projeto permite indexar textos em um banco vetorial e responder perguntas usando apenas o contexto encontrado nesses documentos.

O objetivo é servir como base para chatbots corporativos, especialmente em cenários de atendimento, consulta a documentos internos, FAQ inteligente e suporte baseado em conhecimento privado.

## Sumário

- [Visão Geral](#visão-geral)
- [Tecnologias Utilizadas](#tecnologias-utilizadas)
- [Pré-requisitos](#pré-requisitos)
- [Instalação](#instalação)
- [Configuração](#configuração)
- [Como Executar](#como-executar)
- [Como Usar a API](#como-usar-a-api)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Testes](#testes)
- [Troubleshooting](#troubleshooting)
- [Integrantes](#integrantes)
- [Contribuição](#contribuição)
- [Licença](#licença)
- [Contato e Suporte](#contato-e-suporte)

## Visão Geral

A aplicação funciona em duas etapas principais:

1. Um texto é enviado para a API e dividido em partes menores, chamadas de chunks.
2. Esses chunks são salvos no ChromaDB como vetores e usados posteriormente para recuperar contexto relevante quando uma pergunta é feita.

Quando o usuário faz uma pergunta, a API busca os trechos mais parecidos no banco vetorial e envia esse contexto ao modelo da OpenAI. Isso reduz respostas inventadas e melhora a precisão quando a informação está presente nos documentos indexados.

## Tecnologias Utilizadas

- **Python**: linguagem principal do projeto.
- **FastAPI**: framework para criação da API HTTP.
- **Uvicorn**: servidor ASGI usado para executar a aplicação.
- **Pydantic**: validação dos dados de entrada e saída.
- **Pydantic Settings**: carregamento das variáveis de ambiente.
- **LangChain**: orquestração de embeddings, splitters e integração com LLM.
- **OpenAI**: modelo de linguagem e embeddings.
- **ChromaDB**: banco vetorial local.
- **Pytest**: estrutura para testes automatizados.

## Pré-requisitos

Antes de iniciar, tenha instalado:

- Python **3.11 ou superior**
- Git
- Conta e chave de API da OpenAI

No Windows, confirme a instalação do Python com:

```powershell
python --version
```

## Instalação

Clone o repositório:

```powershell
git clone https://github.com/Afrain/Api-chatbot-RAG-IA
cd Api-chatbot-RAG-IA
```

Crie um ambiente virtual:

```powershell
python -m venv venv
```

Ative o ambiente virtual:

```powershell
.\venv\Scripts\Activate.ps1
```

Instale as dependências:

```powershell
python -m pip install -r requirements.txt
```

> Dica: usar `python -m pip` evita problemas comuns com `pip.exe` apontando para um ambiente virtual antigo.

## Configuração

Crie um arquivo `.env` na raiz do projeto. Você pode usar `.env.example` como referência, se ele existir.

Exemplo:

```env
APP_NAME=Chatbot Atendimento API
APP_VERSION=1.0.0
APP_ENV=development

OPENAI_API_KEY=sua_chave_da_openai
OPENAI_MODEL=gpt-4o-mini

VECTOR_DB_PATH=./data/chroma
```

**Importante:** nunca envie o arquivo `.env` para o GitHub. Ele pode conter chaves sensíveis, como `OPENAI_API_KEY`.

## Como Executar

Com o ambiente virtual ativo, execute:

```powershell
python -m uvicorn app.main:app --reload
```

A API ficará disponível em:

```text
http://127.0.0.1:8000
```

Documentação interativa do Swagger:

```text
http://127.0.0.1:8000/docs
```

Health check:

```text
GET http://127.0.0.1:8000/health
```

Interface web do chatbot:

```text
http://127.0.0.1:8000/chat
```

## Como Usar a API

### Documentos de Teste

O projeto possui uma pasta chamada `arquivos/` com arquivos que podem ser usados para testar a indexação de documentos e o funcionamento do chatbot. Esses arquivos servem como base para validar o fluxo de upload, processamento, armazenamento vetorial e resposta por RAG.

### 1. Indexar um Documento PDF

Endpoint:

```text
POST /api/v1/documents/upload
```

Exemplo com PowerShell:

```powershell
curl.exe -X POST "http://127.0.0.1:8000/api/v1/documents/upload" `
  -F "file=@C:\caminho\documento.pdf;type=application/pdf"
```

Resposta esperada:

```json
{
  "message": "Documento PDF indexado com sucesso.",
  "chunks_created": 1
}
```

### 2. Fazer uma Pergunta

Endpoint:

```text
POST /api/v1/chat/perguntar
```

Exemplo com PowerShell:

```powershell
curl.exe -X POST "http://127.0.0.1:8000/api/v1/chat/perguntar" `
  -H "Content-Type: application/json" `
  -d "{\"answer\":\"O seguro residencial cobre danos causados por incêndio?\"}"
```

Resposta esperada:

```json
{
  "response": "Sim. De acordo com os documentos indexados, o seguro residencial cobre danos causados por incêndio, respeitando as condições e limites previstos na apólice."
}
```

## Estrutura do Projeto

```text
app/
  config/            Configurações e variáveis de ambiente
  controllers/       Rotas HTTP da API
  infrastructure/    Integrações externas, como OpenAI e ChromaDB
  models/            Schemas Pydantic de entrada e saída
  repositories/      Camada de acesso a dados e operações vetoriais
  services/          Regras de negócio e fluxo RAG
  main.py            Ponto de entrada da aplicação FastAPI
tests/               Testes automatizados
requirements.txt     Dependências do projeto
README.md            Documentação do projeto
```

## Testes

Para executar os testes:

```powershell
python -m pytest
```

Se ainda não houver testes implementados, o comando servirá como base para validar futuras evoluções.

## Troubleshooting

### `ModuleNotFoundError: No module named 'infrastructure'`

Use imports absolutos a partir de `app`, por exemplo:

```python
from app.infrastructure.vector_store import VectorStore
```

### `pip install -r requirements.txt` falha com erro no launcher

Execute usando o Python do ambiente virtual:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

Se o ambiente virtual estiver corrompido, recrie:

```powershell
deactivate
Remove-Item -LiteralPath .\venv -Recurse -Force
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### A API responde que não encontrou informação nos documentos

Verifique se:

- O documento foi indexado antes da pergunta.
- O diretório configurado em `VECTOR_DB_PATH` existe e está sendo usado pela aplicação.
- A pergunta está relacionada ao conteúdo enviado.
- A chave `OPENAI_API_KEY` está válida.

### Como acessar a interface web

```text
http://127.0.0.1:8000/
```

ou:

```text
http://127.0.0.1:8000/chat
```

## Integrantes

Este projeto foi desenvolvido por:

| Nome | E-mail |
| --- | --- |
| Afrain da Silva Calixto | calixtoafrain@gmail.com |
| Eveline Ribeiro De Andrade Melo | evelineribi@gmail.com |
| Elandia Andrade | elandia.andrade07@gmail.com |
| Myrella | myrellabarcelos19@gmail.com |
| Yuri Lopes | yurilq@gmail.com |

## Contribuição

Contribuições são bem-vindas. Para colaborar:

1. Crie uma branch para sua alteração.
2. Faça commits pequenos e objetivos.
3. Execute os testes antes de abrir um pull request.
4. Descreva claramente o problema resolvido ou a melhoria proposta.

## Licença

Este projeto está preparado para uso com licença MIT. Caso o repositório ainda não tenha um arquivo `LICENSE`, adicione um antes de distribuir publicamente.

## Contato e Suporte

Para dúvidas, sugestões ou problemas, abra uma issue no repositório ou entre em contato com o mantenedor do projeto.
