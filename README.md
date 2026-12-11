# 🤖 TaskBot — Automação de Integração de Tarefas

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)
![REST API](https://img.shields.io/badge/REST-API-02569B?style=flat)
![BotCity](https://img.shields.io/badge/BotCity-Planned-orange?style=flat)

Robô de automação desenvolvido em Python para integrar dados de planilhas Excel a uma API REST construída em C#/.NET. O projeto aplica conceitos de RPA, validação de dados, integração entre sistemas e tratamento de falhas em um fluxo automatizado de criação de tarefas.

## Visão Geral

**Problema:** a criação manual de tarefas a partir de planilhas exige a leitura, conferência e transferência individual dos dados para o sistema de destino, tornando o processo repetitivo e sujeito a erros.

**Solução:** o TaskBot automatiza esse processo, lendo os registros de uma planilha Excel, validando e normalizando os dados e enviando as tarefas válidas para uma API REST por meio de requisições HTTP.

O robô foi desenvolvido para trabalhar com a [TaskAPI](https://github.com/zVilanova/API-Task), uma API de gerenciamento de tarefas construída com C# e ASP.NET Core.

## Arquitetura

O projeto utiliza uma estrutura modular, separando a leitura dos dados, validação, comunicação com a API e orquestração da execução.

```mermaid

flowchart TD
    A["Planilha Excel"] --> B["Excel Reader"]
    B --> C["Validator"]
    C --> D["Main - Orquestração"]
    D --> E["API Client"]
    E -->|"HTTP POST - JSON"| F["TaskAPI - ASP.NET Core"]
    F --> G[("SQL Server")]

```

### Responsabilidades

| Módulo | Responsabilidade |
|---|---|
| `excel_reader.py` | Localiza e lê a planilha Excel utilizando Pandas. |
| `validator.py` | Valida os campos, trata valores ausentes e normaliza os dados. |
| `api_client.py` | Centraliza as requisições HTTP e adapta os dados ao contrato da API. |
| `main.py` | Orquestra o processamento, separa registros válidos e inválidos e controla o envio das tarefas. |

## Fluxo de Execução

1. **Leitura:** o robô carrega os registros da planilha Excel.
2. **Conversão:** os dados são convertidos em estruturas de dicionário para processamento individual.
3. **Validação:** cada tarefa passa por verificações de tipo, preenchimento e tamanho dos campos.
4. **Classificação:** os registros são separados entre válidos e inválidos.
5. **Integração:** as tarefas válidas são enviadas à TaskAPI por meio de requisições HTTP POST.
6. **Tratamento de falhas:** erros de conexão, timeout e respostas HTTP de erro são capturados individualmente, evitando interromper o processamento dos demais registros.

## Validação e Tratamento de Dados

Antes de enviar qualquer registro à API, o TaskBot executa validações para evitar requisições com dados inconsistentes.

| Campo | Regra aplicada |
|---|---|
| `Título` | Deve ser uma string não vazia, com no máximo 100 caracteres. |
| `Descrição` | Deve ser uma string ou valor ausente. Valores vazios são normalizados para `None`. |
| `Prioridade` | Deve corresponder a `Low`, `Medium` ou `High`, ignorando diferenças de capitalização e espaços externos. |

Os registros que não atendem às regras são classificados como inválidos, com identificação da linha e descrição do erro. Essa etapa evita que problemas nos dados de entrada comprometam o processamento dos demais registros.

## Integração com a TaskAPI

A comunicação entre os projetos ocorre exclusivamente por HTTP. O TaskBot não acessa diretamente o banco de dados: toda persistência é responsabilidade da API.

**Endpoint utilizado:**

| Método | Rota | Descrição |
|---|---|---|
| `POST` | `/api/Tasks` | Cria uma nova tarefa. |

### Exemplo de payload

```json
{
  "title": "Review documentation",
  "description": "Review and update the API endpoints",
  "priority": 2
}
```

A prioridade é convertida para o formato numérico esperado pela API:

| Prioridade | Valor |
|---|---:|
| `Low` | 0 |
| `Medium` | 1 |
| `High` | 2 |

### Tratamento de erros

O cliente HTTP utiliza `raise_for_status()` para identificar respostas HTTP de erro e um timeout para limitar o tempo de espera das requisições.

| Exceção | Situação |
|---|---|
| `Timeout` | A API não respondeu dentro do tempo limite configurado. |
| `ConnectionError` | Não foi possível estabelecer a conexão com a API. |
| `HTTPError` | A API retornou uma resposta HTTP de erro, como 4xx ou 5xx. |

## Resultados da Execução

Na primeira execução de integração, utilizando uma planilha com aproximadamente 100 registros fictícios, foram obtidos os seguintes resultados:

| Indicador | Resultado |
|---|---:|
| Registros válidos | 93 |
| Registros inválidos | 7 |
| Tarefas criadas | 93 |
| Falhas na API | 0 |

Todos os 93 registros válidos foram enviados com sucesso e persistidos no banco de dados da TaskAPI.

## Estrutura do Projeto

```text
TaskBot/
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── api_client.py
│   ├── excel_reader.py
│   └── validator.py
├── tests/
│   ├── __init__.py
│   └── test_validator.py
├── data/
│   └── TaskBot_tarefas_teste.xlsx
├── .gitignore
└── requirements.txt
```

## Executando Localmente

### Pré-requisitos

- Python 3.10 ou superior.
- Git.
- TaskAPI em execução.
- SQL Server configurado para a TaskAPI.

### Clone o repositório

```powershell
git clone https://github.com/zVilanova/TaskBot.git
cd TaskBot
```

### Crie e ative o ambiente virtual

```powershell
python -m venv .venv
```

No Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Instale as dependências

```powershell
pip install -r requirements.txt
```

### Inicie a TaskAPI

Configure e execute a [TaskAPI](https://github.com/zVilanova/API-Task).

Na configuração atual de desenvolvimento, o endpoint utilizado pelo TaskBot é:

```text
http://localhost:5160/api/Tasks
```

### Execute o robô

Na raiz do projeto:

```powershell
python -m src.main
```

### Execute os testes

```powershell
python -m tests.test_validator
```

## Decisões de Arquitetura

| Decisão | Motivo |
|---|---|
| Separação por módulos | Facilita manutenção, testes e evolução independente das responsabilidades. |
| Validação antes do envio | Evita requisições desnecessárias e dados inconsistentes na API. |
| Cliente HTTP isolado | Centraliza a comunicação e o contrato de integração com a TaskAPI. |
| Comunicação via REST | Mantém os projetos independentes, sem acoplamento direto ao banco de dados. |
| Processamento individual | Permite registrar falhas por tarefa sem interromper todo o processamento. |

## Roadmap

- [x] Leitura de planilhas Excel.
- [x] Validação e normalização dos registros.
- [x] Integração HTTP com a TaskAPI.
- [x] Tratamento inicial de erros de conexão, timeout e HTTP.
- [x] Separação das responsabilidades em módulos.
- [ ] Geração de relatórios de execução.
- [ ] Prevenção de registros duplicados e maior confiabilidade em reexecuções.
- [ ] Configuração da URL da API por variável de ambiente.
- [ ] Ampliação dos testes automatizados com pytest.
- [ ] Integração com o framework BotCity.
- [ ] Orquestração e monitoramento das execuções pelo BotCity Maestro.

## Projetos Relacionados

- [TaskAPI — Gerenciador de Tarefas com Chatbot](https://github.com/zVilanova/API-Task)

---

**Status:** Em desenvolvimento.

O fluxo funcional de leitura, validação e integração com a API já foi implementado e testado. As próximas etapas estão concentradas em confiabilidade, observabilidade e orquestração com BotCity.
