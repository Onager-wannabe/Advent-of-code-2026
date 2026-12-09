import numpy as np
import matplotlib.pyplot as plt

def analyze_fourier(text: str, colors: list[str] | None = None) -> None:
    if colors is None:
        colors = ["r", "o", "y", "g", "b", "v"]

    n = len(text)
    if n < 4:
        raise ValueError("Strängen är för kort för Fourieranalys.")

    # Konvertera strängen till en NumPy-array av enskilda tecken
    char_array = np.array(list(text))

    # Samla den totala effekten (power spectrum) över alla färger
    total_power = np.zeros(n // 2 + 1)

    for color in colors:
        # 1. Skapa binär signal: 1.0 där färgen finns, annars 0.0
        # ('?' blir automatiskt 0.0 i alla kanaler och stör inte mönstret)
        signal = (char_array == color).astype(float)

        # 2. Ta bort medelvärdet (DC-komponenten) så att period=oändlighet inte dominerar
        signal -= np.mean(signal)

        # 3. Kör Fast Fourier Transform (rfft för reella signaler)
        fft_vals = np.fft.rfft(signal)
        total_power += np.abs(fft_vals) ** 2

    # Hämta frekvenser (cykler per tecken) och hoppa över index 0 (frekvens 0)
    freqs = np.fft.rfftfreq(n, d=1.0)[1:]
    power = total_power[1:]

    # Omvandla frekvens till periodlängd (antal tecken per cykel)
    periods = 1.0 / freqs

    # Skriv ut de 5 starkaste perioderna i terminalen
    top_indices = np.argsort(power)[::-1][:5]
    print("Topp 5 starkaste perioderna i sekvensen:")
    for rank, idx in enumerate(top_indices, start=1):
        print(f"{rank}. Period: {periods[idx]:.2f} tecken (Styrka: {power[idx]:.1f})")

    # Rita ut spektrumet
    plt.figure(figsize=(10, 5))
    plt.plot(periods, power, color="#4C72B0", linewidth=1.2)
    plt.title("Fourieranalys: Periodicitet i färgsekvensen")
    plt.xlabel("Periodlängd (antal tecken)")
    plt.ylabel("Spektral styrka (Power)")
    plt.grid(True, linestyle="--", alpha=0.5)
    
    # Begränsa X-axeln till t.ex. max 100 teckens period för tydligare bild
    plt.xlim(2, min(2000, n // 2))
    plt.tight_layout()
    plt.show()

# --- Exempel på körning ---
if __name__ == "__main__":
    # Skapa en teststräng med ett dolt mönster som upprepas var 7:e tecken + lite brus/?
#    base = "roygbv?" * 50
#    print(base)
    with open("barcodes.txt", "r", encoding="utf-8") as f:
        long_string = "".join(line.strip() for line in f)

    analyze_fourier(long_string)
