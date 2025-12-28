# World Bank Brazil ETL

Este projeto implementa um pipeline simples de **ETL (Extract, Transform, Load)** utilizando dados públicos da **API do World Bank**.
O objetivo é demonstrar a extração de documentos relacionados ao Brasil, o enriquecimento desses dados com resumos gerados por IA e a persistência do resultado em formato JSON.

---

## 📌 Objetivo

- Consumir a API do World Bank
- Extrair documentos cujo título contenha a palavra **"Brazil"**
- Organizar os dados em um DataFrame pandas
- Enriquecer os documentos com resumos descritivos
- Salvar o resultado final em um arquivo JSON local

Este projeto tem caráter **educacional e demonstrativo**.

---

## 🔄 Pipeline ETL

### 1. Extração (Extract)
- Acessa a API pública do World Bank:
```
https://search.worldbank.org/api/v3/wds
```
- Recupera documentos filtrados pelo parâmetro `display_title=brazil`.

### 2. Transformação e Enriquecimento (Transform)
- Converte a resposta da API em um DataFrame pandas.
- Remove campos irrelevantes.
- Normaliza o índice, criando a coluna `external_id`.
- Enriquece os documentos com resumos textuais (simulando geração por IA).

### 3. Carga (Load)
- Salva o DataFrame final em um arquivo `worldbank_docs_df.json`.
- O arquivo é estruturado no formato **chave → valor**, usando `external_id` como índice.

---

## 🗂 Estrutura do Projeto

```text
.
├── etl.py
├── README.md
└── worldbank_docs_df.json
```