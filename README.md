# 📊 Sales Data ETL Pipeline

> Pipeline de engenharia de dados desenvolvido em Python para automação de processos de ETL (Extract, Transform, Load).

## 📝 Sobre o Projeto
Este projeto simula um fluxo real de engenharia de dados, onde arquivos brutos de vendas são ingeridos, processados para garantir a qualidade dos dados (Data Quality) e exportados para análise de negócio.

O script foi desenhado para ser modular e escalável, focado em manipulação de dados com a biblioteca **Pandas**.

## ⚙️ Funcionalidades

### 1. Extração (Extract)
* Leitura de dados brutos em formato `.csv`.
* Verificação de integridade do arquivo de origem.

### 2. Transformação (Transform)
* **Limpeza de Dados:** Remoção de registros inconsistentes ou nulos (Null Handling).
* **Engenharia de Atributos:** Criação da coluna calculada `total_revenue` (Preço * Quantidade).
* **Tipagem:** Padronização de formatos de dados.

### 3. Carga (Load)
* Exportação dos dados tratados para um arquivo final `sales_report_final.csv` pronto para ser consumido por ferramentas de BI (PowerBI, Tableau) ou inserido em Banco de Dados.

## 🛠️ Tecnologias Utilizadas
* **Python 3.x*
* **Pandas** (Manipulação de Dataframes)
* **OS** (Manipulação de sistema de arquivos)

## 🚀 Como executar

1. Clone o repositório:
```bash
git clone [https://github.com/MatheusCPadilha/sales-data-etl-pipeline.git](https://github.com/MatheusCPadilha/sales-data-etl-pipeline.git)
