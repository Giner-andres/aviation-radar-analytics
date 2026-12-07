# ✈️ Aviation Radar Analytics — Monitoramento de Tráfego Aéreo (End-to-End)

Arquitetura analítica completa desenvolvida para ingestão contínua, modelagem dimensional e visualização executiva do tráfego aéreo no espaço aéreo colombiano, utilizando dados reais em tempo real da **OpenSky Network API**.

[![Power BI Dashboard](https://img.shields.io/badge/📊_Acessar_Dashboard_Interativo-Power_BI_Service-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://app.powerbi.com/view?r=eyJrIjoiMzhlZTE2MjItNTBmMy00Y2ExLWFlYTktMTczOTUwNjg0ZDYyIiwidCI6IjY1OWNlMmI4LTA3MTQtNDE5OC04YzM4LWRjOWI2MGFhYmI1NyJ9)

---

## 🎯 Contexto & Problema de Negócio

O monitoramento de malhas aéreas exige visibilidade rápida sobre densidade de tráfego por faixa horária, perfil de operação das aeronaves (em voo vs. em solo) e origem dos voos para apoiar a gestão de rotas e identificação de gargalos operacionais.

O objetivo deste projeto foi construir um **pipeline de dados de ponta a ponta** sem depender de bases estáticas, integrando coleta automatizada via API, modelagem relacional em banco SQL e entrega visual executiva no Power BI.

---

## 🏗️ Arquitetura da Solução (ETL & Conexão)

```text
[OpenSky API REST] ──(Python / Pandas)──▶ [CSV Raw] ──▶ [MySQL: staging_voos] ──(SQL Star Schema)──▶ [MySQL: dim_aeronave & fato_voos] ──(ODBC 8.0)──▶ [Power BI + Figma]
