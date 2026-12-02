# 🚗 RPA - Monitoramento e Inteligência de Mercado Automotivo

Pipeline automatizado de coleta, estruturação relacional e exportação analítica de veículos seminovos. Desenvolvido em Python com arquitetura modular focada em resiliência operacional (contingência offline) e suporte à tomada de decisão para aquisição de estoque em concessionárias.

---

## 📌 Visão Geral do Projeto

No setor de concessionárias e revenda de veículos, a velocidade na identificação de seminovos abaixo da média de quilometragem e preço de mercado define a margem de lucro na revenda. 

Este projeto automatiza a varredura de anúncios de veículos, persiste os dados brutos em um banco relacional SQLite local e permite que operadores de compras e gerentes de vendas gerem relatórios customizados em formato tabular (`.csv`) prontos para análise imediata em planilhas eletrônicas.

---

## 🏗️ Arquitetura e Engenharia (Padrão IPO)

A solução adota o princípio de responsabilidade única através da arquitetura **Input-Process-Output (IPO)**, distribuída em módulos desacoplados:

* **Entrada (Input):** Raspagem web de anúncios em portais públicos com fallback de cache local.
* **Processamento (Process):** Sanitização de tipos primitivos (`float`/`int`) e persistência transacional em SQLite.
* **Saída (Output):** Consultas parametrizadas por quilometragem e geração de planilha CSV (`utf-8-sig`) para a gerência.

### Detalhamento dos Módulos:
* **`scraper.py` (Ingestão & Resiliência):** Realiza requisições HTTP seguras simulando sessões de navegador (`headers` customizados). Conta com sistema de contingência ativa: caso o servidor remoto responda com bloqueios de acesso (*soft-blocks* ou telas de verificação), a aplicação aciona automaticamente o cache local de contingência (`dados_offline.html`), evitando interrupções operacionais.
* **`database.py` (Armazenamento Relacional):** Gerencia conexões com SQLite, criação idempotente de tabelas, inserção em lote (`executemany`) com tratamento de exceções/rollback e consultas dinâmicas protegidas contra SQL Injection com ordenação via *whitelist*.
* **`exportador.py` (Entrega de Dados):** Formata os dados consultados e gera arquivos `.csv` estruturados com delimitador ponto e vírgula (`;`) e codificação `utf-8-sig`, garantindo compatibilidade nativa com Microsoft Excel e Google Sheets sem falhas de acentuação.
* **`main.py` (Orquestrador):** Conduz o fluxo cronológico das etapas, gerencia saídas em linha de comando (CLI) e fornece interface interativa para parametrização do teto de quilometragem desejado pelo operador.

---

## 🛡️ Destaques Técnicos

* **Arquitetura Resiliente (Fallback Mechanism):** O sistema não trava diante de falhas de conexão ou barreiras de bot; ele consome a última base sanitizada disponível.
* **Integridade Transacional:** Operações no SQLite implementam tratamento robusto de exceções com `rollback()` automático em caso de falha de gravação.
* **Camada de Dados Limpa:** Tratamento rigoroso de tipos primitivos (`float` para preços e `int` para quilometragens), permitindo análises matemáticas e fórmulas imediatas na planilha final.

---

## 📂 Estrutura de Diretórios

```text
automacao-mercado-veiculos/
│
├── data/
│   ├── concessionaria.db       # Banco de dados SQLite local
│   ├── dados_offline.html      # Base HTML de contingência/cache
│   └── relatorios/
│       └── oportunidades_compra.csv  # Relatório final gerado
│
├── database.py                 # Módulo de persistência relacional
├── scraper.py                  # Módulo de extração web e sanitização
├── exportador.py               # Módulo de geração de planilhas CSV
├── main.py                     # Maestro de orquestração e interface CLI
├── executar.bat                # Inicializador rápido para ambiente Windows
├── requirements.txt            # Dependências externas do projeto
└── README.md                   # Documentação técnica do sistema
```

---

## 🚀 Como Executar o Projeto

### Pré-requisitos
* **Python 3.10+** instalado no sistema operacional.
* Gerenciador de pacotes `pip` atualizado.

### Instalação

1. Clone o repositório:
```bash
git clone [https://github.com/AbismoDev/automacao-mercado-veiculos.git](https://github.com/AbismoDev/automacao-mercado-veiculos.git)
cd automacao-mercado-veiculos
```

2. Instale as dependências externas:
```bash
pip install -r requirements.txt
```

### Execução

* **Opção 1 (Via Terminal):**
```bash
py main.py
# ou
python main.py
```

* **Opção 2 (Via Inicializador Windows):**
Dê um duplo clique no arquivo `executar.bat`.

---

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python
* **Web Scraping:** Requests, Beautiful Soup 4
* **Banco de Dados:** SQLite3
* **Manipulação de Arquivos:** CSV, OS (Nativo)
* **Controle de Versão:** Git / GitHub (GitFlow com Feature Branches)