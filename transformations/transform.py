import pandas as pd
import os
from sqlalchemy import create_engine

# =========================
# Lire les données Bronze
# =========================

hespress = pd.read_json("data/bronze/hespress.json")
bbc = pd.read_json("data/bronze/bbc.json")

# =========================
# Fusion des données
# =========================

df = pd.concat([hespress, bbc])

# =========================
# Nettoyage Silver
# =========================

# Supprimer les doublons
df = df.drop_duplicates()

# Nettoyer les espaces
df["title"] = df["title"].str.strip()

# Supprimer les titres vides
df = df[df["title"].notna()]

# Contrôle qualité
# Supprimer les titres trop courts
df = df[df["title"].str.len() > 5]

print("Nombre d'articles après nettoyage :", len(df))

# =========================
# Sauvegarde Silver
# =========================

os.makedirs("data/silver", exist_ok=True)

df.to_csv(
    "data/silver/clean_articles.csv",
    index=False
)

# =========================
# Gold Layer Analytics
# =========================

analytics = df.groupby("source").size().reset_index(name="article_count")

os.makedirs("data/gold", exist_ok=True)

analytics.to_csv(
    "data/gold/articles_by_source.csv",
    index=False
)

# =========================
# Affichage console
# =========================

print("\n=== CLEAN DATA ===")
print(df.head())

print("\n=== ANALYTICS ===")
print(analytics)

# =========================
# Connexion PostgreSQL
# =========================

engine = create_engine(
    "postgresql://admin:admin@localhost:5432/newsdb"
)

# =========================
# Chargement Data Warehouse
# =========================

df.to_sql(
    "articles",
    engine,
    if_exists="replace",
    index=False
)

analytics.to_sql(
    "articles_by_source",
    engine,
    if_exists="replace",
    index=False
)

print("\nData loaded to PostgreSQL successfully")