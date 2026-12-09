import matplotlib.pyplot as plt
from matplotlib.backend_bases import KeyEvent
from collections import defaultdict
import statistics
import math

def measure_distances(text: str, valid_chars: set[str] | None = None) -> dict[tuple[str, str], list[int]]:
    if valid_chars is None:
        valid_chars = {"r", "o", "y", "g", "b", "v"}

    distances: dict[tuple[str, str], list[int]] = defaultdict(list)
    last_seen: dict[str, int] = {}

    for current_idx, char in enumerate(text):
        # Hoppa över '?' och andra tecken som inte är giltiga färger,
        # men låt current_idx fortsätta räkna upp så avståndet blir rätt!
        if char not in valid_chars:
            continue

        for prev_char, prev_idx in last_seen.items():
            dist = current_idx - prev_idx
            distances[(prev_char, char)].append(dist)
            
        last_seen[char] = current_idx

    return dict(distances)

def measure_triplet_distances(
    text: str,
    valid_chars: set[str] | None = None,
    length: int = 3
) -> dict[tuple[str, str], list[int]]:
    if valid_chars is None:
        valid_chars = {"r", "o", "y", "g", "b", "v"}

    distances: dict[tuple[str, str], list[int]] = defaultdict(list)
    last_seen: dict[str, int] = {}

    # Glidande fönster på 3 tecken i taget
    for current_idx in range(len(text) - length + 1):
        triplet = text[current_idx : current_idx + length]

        # Hoppa över tripletten om den innehåller '?' eller ogiltiga tecken
        if not set(triplet).issubset(valid_chars):
            continue

        # Jämför mot alla tidigare sedda tripletter
#        for prev_triplet, prev_idx in last_seen.items():
#            dist = current_idx - prev_idx
#            distances[(prev_triplet, triplet)].append(dist)

        # Uppdatera senaste startindex för denna triplett
#        last_seen[triplet] = current_idx

        if triplet in last_seen:
            dist = current_idx - last_seen[triplet]
            distances[(triplet, triplet)].append(dist)
            
        last_seen[triplet] = current_idx
        
    return dict(distances)   
def browse_histograms(data: dict[tuple[str, str], list[int]]) -> None:
    # Sortera paren i bokstavsordning, t.ex. ('b', 'b'), ('b', 'g')...
    pairs: list[tuple[str, str]] = sorted(data.keys())
    
    if not pairs:
        print("Ingen data att rita ut.")
        return

    current_index: int = 0
    fig, ax = plt.subplots(figsize=(8, 5))

    def draw_plot(idx: int) -> None:
        ax.clear()
        pair = pairs[idx]
        values = data[pair]

        # Skapa staplar centrerade över heltal (1, 2, 3...)
        min_val, max_val = min(values), max(values)
        bins = [x - 0.5 for x in range(min_val, max_val + 2)]

        ax.hist(values, bins=bins, edgecolor="black", color="#4C72B0", alpha=0.85)
        ax.set_title(f"Avstånd: '{pair[0]}' -> '{pair[1]}'  ({idx + 1} av {len(pairs)})", fontsize=13)
        ax.set_xlabel("Avstånd (antal steg)")
        ax.set_ylabel("Frekvens (antal förekomster)")
        ax.grid(axis="y", linestyle="--", alpha=0.5)
        
        # Visa bara heltal på X-axeln om spannet inte är extremt stort
        if max_val - min_val <= 25:
            ax.set_xticks(range(min_val, max_val + 1))

        fig.canvas.draw_idle()

    def on_key(event: KeyEvent) -> None:
        nonlocal current_index
        if event.key in ("right", " ", "enter"):
            current_index = (current_index + 1) % len(pairs)
            draw_plot(current_index)
        elif event.key == "left":
            current_index = (current_index - 1) % len(pairs)
            draw_plot(current_index)
        elif event.key == "escape":
            plt.close(fig)

    # Koppla tangentbordet till fönstret
    fig.canvas.mpl_connect("key_press_event", on_key)
    
    print("Styrning i graf-fönstret: [Högerpil / Mellanslag] = Nästa | [Vänsterpil] = Föregående | [Esc] = Stäng")
    draw_plot(current_index)
    plt.show()

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    # Vi behöver bara testa udda delare upp till kvadratroten av n
    for i in range(3, math.isqrt(n) + 1, 2):
        if n % i == 0:
            return False
    return True

def largest_prime(numbers: list[int]) -> int | None:
    primes = (n for n in numbers if is_prime(n))
    return max(primes, default=None)

# --- Exempel på körning ---
if __name__ == "__main__":
    # Byt ut detta mot din inläsning från filen:
    # with open("filnamn.txt", "r", encoding="utf-8") as f:
    #     long_string = "".join(line.strip() for line in f)
    
    with open("barcodes.txt", "r", encoding="utf-8") as f:
        sequence = "".join(line.strip() for line in f)

    distance_data = measure_distances(sequence)
    triplet_data = measure_triplet_distances(sequence)
#    print(triplet_data)
#    browse_histograms(triplet_data)
#    browse_histograms(distance_data)
 
#sequence = "roygbvrog"
#    data = measure_distances(sequence)

#    print(data)
#    print(data[("r", "o")])  # [1, 1] (avståndet från 'r' till nästa 'o' var 1 båda gångerna)
#    print(data[("r", "r")])  # [6]    (6 steg mellan första 'r' och andra 'r')

    for pair, dist_list in sorted(triplet_data.items()):
        avg_dist = statistics.mean(dist_list)
        min_dist = min(dist_list)
        max_dist = max(dist_list)
        count = len(dist_list)
        print(largest_prime(dist_list))
        #print(f"{pair[0]} -> {pair[1]}: antal={count}, medel={avg_dist:.2f}, min={min_dist}, max={max_dist}")

    print(len(sequence))
