import math
from collections import Counter, defaultdict
import numpy as np
import matplotlib.pyplot as plt

VALID_COLORS = ["r", "o", "y", "g", "b", "v"]
VALID_SET = set(VALID_COLORS)

# ---------------------------------------------------------
# 1. ENTROPI-TEST (Hur nära perfekt slump är strängen?)
# ---------------------------------------------------------
def analyze_entropy(text: str) -> None:
    clean = [c for c in text if c in VALID_SET]
    total = len(clean)
    counts = Counter(clean)

    # Shannon-entropi: H = -sum(p * log2(p))
    entropy = 0.0
    for color in VALID_COLORS:
        p = counts[color] / total
        if p > 0:
            entropy -= p * math.log2(p)

    # Maximal möjlig entropi för 6 jämnt fördelade tecken är log2(6) ≈ 2.585 bitar
    max_entropy = math.log2(len(VALID_COLORS))
    efficiency = (entropy / max_entropy) * 100

    print("=== 1. ENTROPI & FÖRDELNING ===")
    print(f"Totalt antal giltiga tecken: {total} (exklusive '?')")
    print(f"Uppmätt entropi: {entropy:.4f} bitar/tecken (Max vid ren slump: {max_entropy:.4f})")
    print(f"Slumpgrad: {efficiency:.2f}% (100% = helt jämn slump, <95% = tydlig struktur/snedfördelning)")
    
    # Visa fördelning per färg
    dist_str = ", ".join(f"{c}: {counts[c]} ({counts[c]/total*100:.1f}%)" for c in VALID_COLORS)
    print(f"Fördelning: {dist_str}\n")


# ---------------------------------------------------------
# 2. ÖVERGÅNGSMATRIS / MARKOVKEDJA (Vilka färger följer varandra?)
# ---------------------------------------------------------
def analyze_transitions(text: str) -> np.ndarray:
    idx_map = {c: i for i, c in enumerate(VALID_COLORS)}
    n_colors = len(VALID_COLORS)
    matrix = np.zeros((n_colors, n_colors), dtype=float)

    # Räkna direkta övergångar (hoppa över om något av tecknen är '?')
    for i in range(len(text) - 1):
        c1, c2 = text[i], text[i + 1]
        if c1 in VALID_SET and c2 in VALID_SET:
            matrix[idx_map[c1], idx_map[c2]] += 1

    # Gör om till sannolikheter per rad (varje rad summerar till 100%)
    row_sums = matrix.sum(axis=1, keepdims=True)
    prob_matrix = np.divide(matrix, row_sums, out=np.zeros_like(matrix), where=row_sums != 0) * 100

    print("=== 2. ÖVERGÅNGSSANNOLIKHETER (%) ===")
    print("Rad = Nuvarande färg | Kolumn = Nästa färg (Vid ren slump är alla ~16.7%)")
    header = "     " + " ".join(f"{c:>6}" for c in VALID_COLORS)
    print(header)
    for i, c in enumerate(VALID_COLORS):
        row_str = " ".join(f"{val:5.1f}%" for val in prob_matrix[i])
        print(f"  {c}: {row_str}")
    print()
    return prob_matrix


# ---------------------------------------------------------
# 3. AUTOKORRELATION (Hittar lokala upprepningar & förskjutna mönster)
# ---------------------------------------------------------
def analyze_autocorrelation(text: str, max_lag: int = 100) -> np.ndarray:
    n = len(text)
    max_lag = min(max_lag, n // 2)
    
    # Beräkna andelen matchande tecken vid förskjutning (lag) k = 1, 2, ..., max_lag
    # Ignorerar positioner där någon av strängarna har '?'
    matches_per_lag = np.zeros(max_lag)
    
    char_arr = np.array(list(text))
    is_valid = np.isin(char_arr, VALID_COLORS)

    for lag in range(1, max_lag + 1):
        slice1 = char_arr[:-lag]
        slice2 = char_arr[lag:]
        valid_pairs = is_valid[:-lag] & is_valid[lag:]
        
        if np.any(valid_pairs):
            matches = (slice1[valid_pairs] == slice2[valid_pairs])
            matches_per_lag[lag - 1] = np.mean(matches) * 100

    # Hitta de 5 förskjutningar som ger högst självmatchning
    top_lags = np.argsort(matches_per_lag)[::-1][:5]
    print("=== 3. AUTOKORRELATION (TOPP 5 FÖRSKJUTNINGAR) ===")
    print("Vid ren slump med 6 färger bör matchningen ligga runt ~16.7%:")
    for rank, idx in enumerate(top_lags, start=1):
        print(f"{rank}. Förskjutning (lag) {idx + 1} steg: {matches_per_lag[idx]:.2f}% matchning")
    print()
    return matches_per_lag


# ---------------------------------------------------------
# KÖR ALLT & RITA UPP VISUALISERINGAR
# ---------------------------------------------------------
def run_full_analysis(text: str, max_lag: int = 100) -> None:
    analyze_entropy(text)
    prob_matrix = analyze_transitions(text)
    autocorr = analyze_autocorrelation(text, max_lag=max_lag)

    # Rita ut Övergångsmatris + Autokorrelation sida vid sida
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    # Vänster: Heatmap över övergångar
    im = ax1.imshow(prob_matrix, cmap="YlGnBu", vmin=0, vmax=max(35, np.max(prob_matrix)))
    ax1.set_xticks(range(len(VALID_COLORS)))
    ax1.set_yticks(range(len(VALID_COLORS)))
    ax1.set_xticklabels(VALID_COLORS)
    ax1.set_yticklabels(VALID_COLORS)
    ax1.set_xlabel("Nästa färg")
    ax1.set_ylabel("Nuvarande färg")
    ax1.set_title("Övergångsmatris (Markovkedja %)")
    
    # Skriv ut siffrorna i rutorna
    for i in range(len(VALID_COLORS)):
        for j in range(len(VALID_COLORS)):
            val = prob_matrix[i, j]
            text_color = "white" if val > 25 else "black"
            ax1.text(j, i, f"{val:.1f}%", ha="center", va="center", color=text_color, fontsize=9)
    fig.colorbar(im, ax=ax1, fraction=0.046, pad=0.04)

    # Höger: Autokorrelation
    lags = np.arange(1, len(autocorr) + 1)
    ax2.plot(lags, autocorr, color="#4C72B0", linewidth=1.3, label="Uppmätt matchning")
    ax2.axhline(100 / 6, color="red", linestyle="--", alpha=0.7, label="Slumpnivå (16.7%)")
    ax2.set_title("Autokorrelation (Självlikhet vid förskjutning)")
    ax2.set_xlabel("Förskjutning / Lag (antal tecken)")
    ax2.set_ylabel("Andel identiska tecken (%)")
    ax2.legend()
    ax2.grid(True, linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    # Läs in din fil:
    with open("barcodes.txt", "r", encoding="utf-8") as f:
        long_string = "".join(line.strip() for line in f)

    run_full_analysis(long_string, max_lag=2000)
