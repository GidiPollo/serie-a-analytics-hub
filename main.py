import pandas as pd
import glob
import matplotlib.pyplot as plt

# Trova tutti i CSV nella cartella data
file_list = glob.glob("data/*.csv")

# Leggi e unisci tutti i CSV
df_list = [pd.read_csv(f) for f in file_list]
full_data = pd.concat(df_list, ignore_index=True)

# --- Statistiche generali ---
print("Numero totale partite:", len(full_data))
print("Prime 5 righe:")
print(full_data.head())

home_wins = sum(full_data['FTHG'] > full_data['FTAG'])
away_wins = sum(full_data['FTHG'] < full_data['FTAG'])
draws = sum(full_data['FTHG'] == full_data['FTAG'])

print("\nStatistiche dal 2015-16 al 2024-25:")
print("Vittorie casa:", home_wins)
print("Pareggi:", draws)
print("Vittorie trasferta:", away_wins)

# --- Preparazione dati per grafico ---
# Estrai stagione dal Date (primi due numeri anno)
# Esempio: "22/08/15" -> stagione "15/16"
def get_season(date_str):
    year = int(date_str.split('/')[-1])
    if year < 10:
        year += 2000
    else:
        year += 2000
    return f"{str(year-1)[-2:]}/{str(year)[-2:]}"

full_data['Season'] = full_data['Date'].apply(get_season)

# Lista stagioni ordinate
seasons = sorted(full_data['Season'].unique())

# Vittorie casa/trasferta per stagione
home_wins_per_season = []
away_wins_per_season = []

for s in seasons:
    df_s = full_data[full_data['Season'] == s]
    home_wins_per_season.append(sum(df_s['FTHG'] > df_s['FTAG']))
    away_wins_per_season.append(sum(df_s['FTHG'] < df_s['FTAG']))

# --- Grafico ---
plt.figure(figsize=(12,6))
plt.plot(seasons, home_wins_per_season, marker='o', label='Vittorie Casa')
plt.plot(seasons, away_wins_per_season, marker='o', label='Vittorie Trasferta')
plt.title('Vittorie Casa/Trasferta per Stagione (Serie A 2015-16 → 2024-25)')
plt.xlabel('Stagione')
plt.ylabel('Numero di vittorie')
plt.legend()
plt.grid(True)

# Salva il grafico come PNG
plt.savefig("vittorie_casa_trasferta.png")

# Mostra il grafico
plt.show()