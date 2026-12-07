import os
import time
from datetime import datetime
import pandas as pd
import requests

# Área de captura (Colômbia inteira)
bbox_colombia = [-4.00, -79.00, 12.50, -67.00]

# Endpoint da API OpenSky
url = "https://opensky-network.org/api/states/all"
parametros = {
    "lamin": bbox_colombia[0],
    "lomin": bbox_colombia[1],
    "lamax": bbox_colombia[2],
    "lomax": bbox_colombia[3],
}

usuario_opensky = os.getenv("OPENSKY_USER")
senha_opensky = os.getenv("OPENSKY_PASS")

os.makedirs("data_raw", exist_ok=True)
caminho_salvamento = "data_raw/voos_colombia_historico_proprio.csv"

print("--- Iniciando o Radar (Captura Contínua) ---")
print("O script vai buscar dados a cada 5 minutos. Pressione Ctrl+C no terminal para parar.\n")

# Loop infinito de captura
while True:
    agora_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        print(f"[{agora_str}] Buscando aviões no radar...")

        auth = (usuario_opensky, senha_opensky) if usuario_opensky and senha_opensky else None
        response = requests.get(url, params=parametros, auth=auth, timeout=15)

        if response.status_code == 200:
            dados = response.json()
            voos = dados.get("states", [])

            if voos:
                colunas = [
                    "icao24", "callsign", "origin_country", "time_position", "last_contact",
                    "longitude", "latitude", "baro_altitude", "on_ground", "velocity",
                    "true_track", "vertical_rate", "sensors", "geo_altitude", "squawk",
                    "spi", "position_source",
                ]

                df = pd.DataFrame(voos, columns=colunas)
                df["data_extracao"] = agora_str

                if os.path.exists(caminho_salvamento):
                    df.to_csv(caminho_salvamento, mode="a", header=False, index=False)
                else:
                    df.to_csv(caminho_salvamento, mode="w", header=True, index=False)

                print(f"[{agora_str}] Sucesso! {len(df)} aviões empilhados na base. Descansando por 5 min...")
            else:
                print(f"[{agora_str}] Radar limpo. Nenhum avião detectado.")
        else:
            print(f"[{agora_str}] Erro na API: Status {response.status_code}")

    except Exception as e:
        print(f"[{agora_str}] Ocorreu um erro na requisição: {e}")

    time.sleep(300)
