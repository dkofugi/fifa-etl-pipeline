# ⚽ FIFA 21 — ETL Pipeline (Pandas + MySQL)

## 📌 Objetivo
Construir um pipeline de ETL simulando um cenário real de Engenharia de Dados, 
transformando dados brutos e inconsistentes em dados confiáveis, tipados e prontos para análise.

---

## 🏗️ Arquitetura do Projeto

- **Extract**: CSV bruto (Kaggle – FIFA 21)
- **Transform**: Limpeza, padronização e tipagem usando Pandas
- **Load**: Carga dos dados tratados em MySQL

---
## 🧹 Data Cleaning & Transformation

Este projeto inclui uma etapa robusta de limpeza, padronização e normalização dos dados, preparando o dataset para análises e uso em pipelines analíticos.

🔹 Padronização de Schema (Tipos e Estrutura)

Conversão de colunas originalmente textuais para tipos numéricos adequados
(Height, Weight, Value, Wage, Release Clause, Hits)

Conversão de colunas de data para datetime
(Loan Date End)

Normalização da coluna Contract, que foi desmembrada em múltiplas colunas:

contract_start

contract_end

contract_status

🔹 Limpeza e Padronização de Formatação

Remoção de símbolos e caracteres especiais em colunas numéricas
(OVA, W/F, SM, IR)

Tratamento de valores monetários (€, K, M) e conversão para formato numérico consistente

Padronização de strings em colunas categóricas (ex: Club)

Remoção de colunas irrelevantes para análise e modelagem
(photourl, playerurl)

🔹 Melhoria da Qualidade dos Dados

Tratamento de valores nulos em colunas críticas (Loan Date End, Hits)

Padronização de colunas com valores ambíguos (SM, IR)

Correção de inconsistências em colunas que misturavam texto e valores numéricos (Hits)


## 🛠️ Tecnologias Utilizadas

- Python
- Pandas
- MySQL
- SQLAlchemy
- Jupyter Notebook

## 🚀 Como Executar o Projeto

1. Clone o repositório
```bash
git clone <url-do-repositorio>
Instale as dependências

pip install pandas sqlalchemy pymysql


Execute o pipeline de carga

python src/load_to_mysql.py

