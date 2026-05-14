# Desafio Técnico – Engenharia de Dados & IA

## Contexto

Este desafio tem como objetivo avaliar sua capacidade de desenhar, implementar e explicar uma pipeline completa de dados, utilizando ferramentas open source, boas práticas de engenharia de dados, backend, arquitetura, Docker e documentação técnica.

<br>

---

<br>

# Estrutura do Projeto

## O objetivo desta aplicação é demonstrar:

- Integração de agentes de IA com APIs internas
- Tool Calling utilizando OpenAI Agents SDK
- Fallback automático para PokéAPI
- Observabilidade básica
- Frontend estilo ChatGPT
- Arquitetura containerizada com Docker Compose

<br>

---

<br>

## 1. Visão geral da arquitetura

```text
.
├── .env
├── docker-compose.yaml
├── README.md
├── requirements.txt
│
├── agent
│   ├── backend
│   │   ├── Dockerfile
│   │   ├── requirements.txt
│   │   └── app
│   │       ├── agent.py
│   │       ├── config.py
│   │       ├── main.py
│   │       ├── state.py
│   │       └── tools
│   │           ├── internal_api.py
│   │           └── pokemon_tools.py
│   │
│   └── frontend
│       ├── .env
│       ├── Dockerfile
│       ├── eslint.config.js
│       ├── index.html
│       ├── package-lock.json
│       ├── package.json
│       ├── vite.config.js
│       └── src
│           ├── App.css
│           ├── App.jsx
│           ├── index.css
│           └── main.jsx
├── airflow_totvs
│   ├── config
│   ├── dags
│   │   ├── dag_etl_poke_eventual.py
│   │   ├── dag_etl_poke_lista.py
│   │   └── scripts
│   │       ├── extract.py
│   │       ├── load.py
│   │       └── transform.py
│   ├── logs
│   └── plugins
├── api
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── data
│   └── raw
│       └── pikachu.json
├── db
│   └── init.sql
```
<br>

---

<br>

## 2. Tecnologias Utilizadas e justificativa

Neste projeto, priorizei ferramentas modernas que equilibram facilidade de desenvolvimento, performance e organização. Abaixo estão as principais escolhas e suas justificativas:

### Infraestrutura e Dados
* **Apache Airflow**: É o responsável pelo processo de **ETL** (extração, transformação e carga). Ele orquestra a ingestão dos dados, buscando as informações na PokéAPI conforme a lista desejada e garantindo que tudo seja salvo corretamente no banco de dados.
* **PostgreSQL**: Escolhido como o banco de dados principal por ser extremamente confiável e seguro para armazenar todas as informações coletadas e processadas.
* **Docker & Docker Compose**: Utilizados para garantir que o projeto rode exatamente da mesma forma em qualquer computador, isolando o ambiente do banco, do Airflow e das APIs.

### APIs
* **OpenAI API**: Adiciona uma camada de inteligência ao projeto, permitindo que o sistema analise dados e interaja de forma mais natural e inteligente.
* **PokéAPI**: Utilizada como nossa fonte externa de dados, fornecendo todas as informações necessárias sobre os Pokémon.

### Backend
* **Python 3.12 & FastAPI**: Esta combinação foi escolhida por ser muito rápida e moderna. O sistema consegue processar informações e responder quase instantaneamente.
* **OpenAI Agents SDK**: Ferramenta que ajuda a organizar como a inteligência artificial toma decisões dentro do código, deixando o comportamento do sistema mais fluido.
* **SQLAlchemy**: Funciona como uma ponte organizada entre o código e o banco de dados, garantindo que as informações sejam salvas e buscadas com segurança.
* **HTTPX**: É o que permite ao sistema "conversar" com as APIs externas de forma ágil, sem travamentos durante a espera por respostas.

### Frontend
* **React & Vite**: Utilizados para criar uma interface moderna, visualmente limpa e que carrega muito rápido para o usuário final.
* **Axios**: Ferramenta responsável por fazer a comunicação entre o site e o servidor, garantindo que os dados apareçam na tela assim que solicitados.

<br>

---

<br>

## 3. Como subir o projeto passo a passo

### 3.1 Pré-requisitos

* Docker Desktop
* Docker Compose
* Conta OpenAI com billing ativo
* API Key OpenAI

### 3.2 Passo a Passo

#### 3.2.1 Download do projeto
* Opção 1, Realize o download do arquivo ZIP do projeto para a máquina local e descompacte em um diretório.
```env
https://github.com/reinaldovitorinojr/totvs-desafio-data-engineer-spec/tree/main
```

* Opção 2, Realize o git clone do projeto.
```env
https://github.com/reinaldovitorinojr/totvs-desafio-data-engineer-spec.git
```


#### 3.2.2 Configurando o arquivo .env

* Criar um arquivo chamado **.env** dentro da raiz do projeto, alterando o valor da variável "OPENAI_API_KEY" com a chave da OpenAI.

##### Exemplo:

```env
#################################
# AIRFLOW
#################################
AIRFLOW_UID=50000
AIRFLOW_DB_USER=airflow
AIRFLOW_DB_PASSWORD=airflow
AIRFLOW_DB_NAME=airflow

#################################
# POSTGRES
#################################
POKEMON_DB_NAME=pokemon_db
POKEMON_DB_USER=pokemon_user
POKEMON_DB_PASSWORD=pokemon_password
POKEMON_DB_HOST=postgres-pokemon
POKEMON_DB_PORT=5432

#################################
# OPENAI
#################################
OPENAI_API_KEY=sk-proj-xxxxxxxx
MODEL_NAME=gpt-4.1-mini

#################################
# INTERNAL API
#################################
INTERNAL_API_URL=http://pokemon-api:8000
```

* Criar outro arquivo chamado **.env** dentro do diretório **agent/frontend/.env**

##### Exemplo

```env
VITE_API_URL=http://localhost:8001
```

#### 3.2.3 Subindo o Docker
* Abra o terminal ou prompt de comando e navegue até a pasta onde estão os arquivos.
* Execute o comando abaixo para criar as imagens Docker:
```bash
docker compose up projeto-pokemon-init
```
* Execute o comando abaixo para inicializar o ambiente:
```bash
docker compose up
```

#### 3.2.4 Containers esperados

* projeto-pokemon (principal)
* airflow-worker-1
* airflow-webserver-1
* airflow-triggerer-1
* airflow-scheduler-1
* airflow-redis
* airflow-postgres
* pokemon-postgres
* pokemon-api
* pokemon-agent-frontend
* pokemon-agent-backend

#### 3.2.5 Acessando as Ferramentas

* **Airflow:** User: airflow e Senha: airflow

```text
http://localhost:8080/login
```

* **Postgresql:** Utilize o DBeaver para acessar o banco de dados ou alguma ferramenta similar.

> [!NOTE]
> **Observação Importante:** Se você tiver o PostgreSQL instalado na sua máquina rodando na porta 5432, desligue-o ou haverá conflito de portas impedindo a inicialização do Airflow.


* **Frontend**:
```text
http://localhost:5173
```

* **API Interna**:
```text
http://localhost:8000
```

<br>

---

<br>

### 4. Como executar a pipeline

* Após acessar o **Airflow** conforme as instruções do tópico 3.2.5, temos 2 opções de execução:
    * **Ingestão em Lote (Batch)**
        * **DAG**: `dag_etl_poke_lista.py`
        * **Funcionamento**: Processa a lista definida na variável `lista_pokemons` no Admin do Airflow.
    * **Ingestão On-demand (Eventual)**
        * **DAG**: `dag_etl_poke_eventual.py`
        * **Funcionamento**: Execução manual via "Trigger DAG w/ config", solicitando o nome do Pokémon via parâmetro.

* **Reprocessamento:** O pipeline implementa uma lógica de Upsert (Update + Insert), garantindo a idempotência do processo e atualizando a coluna updated_at em registros já existentes.

<br>

---

<br>

### 5. Como acessar a API
* **API Interna**:
```text
http://localhost:8000
```
* **API Interna Swagger**: Neste link é possível visualizar os endpoints ativos, descrições, parâmetros e exemplos de requests.
```text
http://localhost:8000/docs
``` 
* Lista dos endpoints:
    * Listagem de Pokémon
    * Busca Pokemon por nome ou ID
    * Filtros por tipo
    * Estatísticas Gerais
    * Quantidade de Pokemons por Tipo

<br>

---

<br>

### 6. Como executar o agente de IA
#### 6.1 Link do Frontend
```text
http://localhost:5173
```

#### 6.2 Funcionalidades do Agente de IA
* O agente é capaz de:
    * Responder perguntas sobre Pokémon
    * Consultar API interna
    * Fazer fallback automático para PokéAPI
    * Identificar origem da resposta
    * Utilizar Tool Calling
    * Executar consultas estruturadas

#### 6.3 Fluxo do Agente
```text
Usuário
   ↓
Frontend React
   ↓
FastAPI Backend
   ↓
OpenAI Agents SDK
   ↓
Tool Calling
   ↓
Internal API
   ↓ (fallback)
PokéAPI
```

#### 6.4 Fluxo da Estratégia de Fallback
```text
Pergunta
   ↓
Internal API
   ↓
Encontrou?
 ├── Sim → retorna
 └── Não
       ↓
    PokéAPI
```

#### 6.5 Origem das Respostas

* O frontend informa a origem dos dados:
```text
🟢 Fonte: Internal API
```
```text
🌐 Fonte: PokéAPI
```

#### 6.6 Observabilidade
* A aplicação possui logs de:
    * Tool calls
    * Latência
    * Fonte utilizada
    * Errors
    * Requests

* Exemplo:
```text
[SOURCE] tentando internal_api
[SUCCESS] internal_api latency=0.12s
```
* Facilitando no debug e no monitoramento de custos da API da OpenAI.


#### 6.7 Características do Frontend
* Layout estilo ChatGPT
* Loading indicator
* Scroll automático
* Separação visual de mensagens
* Exibição da origem da resposta

<br>

---

<br>

### 7. Exemplos de perguntas e respostas esperadas do agente

**Usuário:** "Quem é Pikachu?"
> **🤖 Assistente:** Pikachu é um Pokémon com ID 25. Ele tem uma experiência base de 112. Se desejar mais informações específicas sobre ele, por favor, me avise!
> 
> 🟢 **Fonte:** Internal API

---

**Usuário:** "Quem é Charizard?"
> **🤖 Assistente:** Charizard é um Pokémon com o ID 6 e possui uma experiência base de 240. Se quiser mais detalhes sobre Charizard, posso buscar informações adicionais. Deseja?
> 
> 🟢 **Fonte:** Internal API

---

**Usuário:** "Quem é Charizard?"
> **🤖 Assistente:** Charizard é um Pokémon com o ID 6 e possui uma experiência base de 240. Se quiser mais detalhes sobre Charizard, posso buscar informações adicionais. Deseja?
> 
> 🟢 **Fonte:** Internal API

---

**Usuário:** "Liste Pokémon do tipo fogo"
> **🤖 Assistente:** Pokémon do tipo fogo não foram encontrados pela busca pelo nome "fire". Deseja que eu tente listar os Pokémon do tipo fogo de outra forma?
> 
> 🌐 **Fonte:** PokéAPI

---

**Usuário:** "Compare Pikachu e Charizard"
> **🤖 Assistente:** Aqui está uma comparação básica entre Pikachu e Charizard baseada nas informações disponíveis: - Pikachu: - ID: 25 - Experiência base: 112 - Charizard: - ID: 6 - Experiência base: 240 Charizard tem uma experiência base significativamente maior que Pikachu, o que geralmente indica um Pokémon mais forte ou com maior potencial em batalhas. Se desejar, posso buscar mais detalhes específicos para uma comparação mais completa, como tipos, habilidades, estatísticas base e movimentos. Quer que eu faça isso?
> 
> 🟢 **Fonte:** Internal API


<br>

---

<br>

### 8. Melhorias Futuras
* Streaming de respostas
* Cards de Pokémon
* Memória conversacional
* Redis
* Tracing avançado
* Dashboard observabilidade
* Autenticação
* Multi-agent orchestration

<br>

---

<br>

### 9. Documentações Oficiais

#### Origem desafio

[https://github.com/TOTVS-Governanca-de-Dados/desafio-data-engineer-spec](https://github.com/TOTVS-Governanca-de-Dados/desafio-data-engineer-spec)

#### OpenAI Agents SDK

[https://openai.github.io/openai-agents-python/](https://openai.github.io/openai-agents-python/)

#### OpenAI Platform

[https://platform.openai.com/](https://platform.openai.com/)

#### FastAPI

[https://fastapi.tiangolo.com/](https://fastapi.tiangolo.com/)

#### PokéAPI

[https://pokeapi.co/](https://pokeapi.co/)

#### React

[https://react.dev/](https://react.dev/)

#### Docker Compose

[https://docs.docker.com/compose/](https://docs.docker.com/compose/)