-- =====================================================================
-- Modelagem Dimensional (Star Schema) - Aviation Radar Analytics
-- Origem: tabela staging_voos (carga do CSV gerado via Python/OpenSky)
-- =====================================================================

USE radar_colombia_db;

-- 1. Criação da Tabela Dimensão: Aeronaves
DROP TABLE IF EXISTS dim_aeronave;

CREATE TABLE dim_aeronave AS
SELECT 
    icao24 AS id_aeronave,
    NULLIF(TRIM(MAX(callsign)), '') AS codigo_voo,
    MAX(origin_country) AS pais_origem
FROM staging_voos
GROUP BY icao24;

ALTER TABLE dim_aeronave
ADD PRIMARY KEY (id_aeronave);

-- Tratamento de códigos de voo ausentes
SET SQL_SAFE_UPDATES = 0;
UPDATE dim_aeronave
SET codigo_voo = 'Sem Dados'
WHERE codigo_voo IS NULL OR codigo_voo = '';
SET SQL_SAFE_UPDATES = 1;

-- 2. Criação da Tabela Fato: Telemetria de Voos
DROP TABLE IF EXISTS fato_voos;

CREATE TABLE fato_voos AS
SELECT 
    icao24 AS id_aeronave,
    data_extracao,
    latitude,
    longitude,
    baro_altitude AS altitude_barometrica,
    velocity AS velocidade,
    true_track AS rumo_aeronave,
    vertical_rate AS taxa_vertical,
    on_ground AS no_solo
FROM staging_voos;

-- Definição da Chave Primária Composta e integridade referencial
ALTER TABLE fato_voos
ADD PRIMARY KEY (id_aeronave, data_extracao);
