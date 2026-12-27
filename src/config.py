from pathlib import Path

SEED = 66
TEST_SIZE = 0.2

# Illustrative payoffs: gain from a good client, loss from a defaulter
G = 1
L = 5

# Approving has positive expected utility only while P(default) < G / (G + L)
CUTOFF = G / (G + L)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "cs-training.csv"
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"
