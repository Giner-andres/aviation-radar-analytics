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
```

1. **Ingestão Contínua (`scripts/extrair_voos.py`):** Script em Python que consulta o endpoint REST da OpenSky Network a cada 5 minutos filtrando o perímetro geográfico da Colômbia (*bounding box*), estrutura os campos de telemetria com Pandas e empilha o histórico em CSV com credenciais protegidas via variáveis de ambiente.
2. **Modelagem Dimensional (`scripts/modelagem_star_schema.sql`):** A partir da tabela de *staging* no banco `radar_colombia_db` (MySQL), os dados brutos são limpos e estruturados em um **Star Schema**:
   * **`dim_aeronave`:** Dimensão deduplicada por `id_aeronave` (`icao24`), padronização de colunas e tratamento de códigos de voo ausentes (`'Sem Dados'`).
   * **`fato_voos`:** Tabela fato com métricas de telemetria (latitude, longitude, altitude barométrica, velocidade, rumo, taxa vertical e status em solo) com **Chave Primária Composta** (`id_aeronave`, `data_extracao`).
3. **Integração via ODBC:** Conexão estruturada no Power BI Desktop via **MySQL ODBC 8.0 Unicode Driver** (DSN `Conexao_Radar`), garantindo leitura direta das tabelas modeladas no banco local.

<p align="center">
  <img src="./Arquitetura%20ODBC.jpeg" alt="Conexão ODBC entre Power BI e MySQL" width="850"/>
</p>

---

## 📊 Visão Executiva do Dashboard

O layout foi projetado no **Figma** seguindo princípios de UI/UX corporativo, hierarquia visual e **Framework P.R.E.P.** (Data Storytelling), utilizando o visual nativo **Azure Maps** em escala de cinza para destacar os corredores aéreos sem poluição visual.

### 1. Operational Summary
Monitoramento do volume de aeronaves por hora de extração, distribuição de status (*In Flight* vs. *On Ground*) e detalhamento operacional por código de voo.

<p align="center">
  <img src="./Op.%20Summary.jpeg" alt="Tela Operational Summary do Dashboard" width="850"/>
</p>

### 2. Live Radar
Visão geográfica das aeronaves no espaço aéreo colombiano, ranking dos principais países de origem e análise de correlação entre velocidade e altitude (*Flight Profile: Speed vs. Altitude*).

<p align="center">
  <img src="./Live%20Radar.jpeg" alt="Tela Live Radar do Dashboard" width="850"/>
</p>

---

## 💡 Principais Insights & Recomendações

* **Concentração de Tráfego e Corredores Críticos:** O radar evidencia alta densidade de movimentação no eixo central (Bogotá / Medellín / Cali), permitindo mapear horários de pico operacional (como a janela das 10h–12h e 15h–16h) para dimensionamento de equipe e slots.
* **Perfil de Origem Internacional:** Forte representatividade de aeronaves com registro nos Estados Unidos e Colômbia, seguidos por rotas regionais (Chile e Panamá), destacando os principais fluxos comerciais da malha.
* **Correlação Velocidade × Altitude:** O gráfico de dispersão valida o comportamento esperado de cruzeiro e destaca rapidamente *outliers* (aeronaves em aproximação, decolagem ou solo) para auditoria operacional.

---

## 🛠️ Tecnologias Utilizadas

* **Extração & Tratamento:** Python (Requests, Pandas, OS, Datetime)
* **Banco de Dados & Modelagem:** MySQL, SQL (DDL/DML, Star Schema, Chave Composta), Driver ODBC 8.0
* **Visualização & UI/UX:** Power BI Desktop, DAX, Azure Maps, Figma

---

## 📂 Estrutura do Repositório

```text
aviation-radar-analytics/
├── scripts/
│   ├── extrair_voos.py             # Coleta contínua na OpenSky API via Python
│   └── modelagem_star_schema.sql   # Limpeza e criação de dim_aeronave e fato_voos no MySQL
├── Arquitetura ODBC.jpeg           # Evidência da conexão Power BI <-> ODBC <-> MySQL
├── Op. Summary.jpeg                # Tela Operational Summary
├── Live Radar.jpeg                 # Tela Live Radar
└── README.md                       # Documentação executiva do projeto
```

---

## 📫 Contato

Desenvolvido por **Giner Andres Lozano** — Analista de Dados & BI.  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/giner-andres)
[![Email](https://img.shields.io/badge/Email-D14836?style=flat-square&logo=gmail&logoColor=white)](mailto:giner1895@gmail.com)
