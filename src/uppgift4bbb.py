import math
from PIL import Image

def string_to_image(
    text: str,
    output_path: str = "sekvens.png",
    width: int | None = None,
    pixel_size: int = 10
) -> None:
    # Färgkarta i RGB-format (Röd, Grön, Blå)
    color_map: dict[str, tuple[int, int, int]] = {
        "r": (230, 25, 75),    # Röd (Red)
        "o": (245, 130, 48),   # Orange
        "y": (255, 225, 25),   # Gul (Yellow)
        "g": (60, 180, 75),    # Grön (Green)
        "b": (0, 130, 200),    # Blå (Blue)
        "v": (145, 30, 180),   # Violett (Violet)
        "?": (0, 0, 0),        # Svart (Black)
    }
    fallback_color = (128, 128, 128)  # Grå om oväntat tecken dyker upp

    if not text:
        raise ValueError("Strängen är tom.")

    # Om ingen bredd anges gör vi bilden ungefär kvadratisk
    if width is None:
        width = math.isqrt(len(text)) or 1

    # Räkna ut hur många rader (höjd) som krävs
    height = math.ceil(len(text) / width)

    # Skapa en ny RGB-bild med svart bakgrund
    img = Image.new("RGB", (width, height), color=(0, 0, 0))

    # Konvertera varje tecken till en RGB-tupel
    pixels = [color_map.get(char, fallback_color) for char in text]
    
    # Fyll ut sista raden med svart om strängen inte går jämnt ut
    pixels.extend([(0, 0, 0)] * (width * height - len(pixels)))
    
    img.putdata(pixels)

    # Förstora bilden utan att sudda ut kanterna (NEAREST bevarar skarpa rutor)
    if pixel_size > 1:
        img = img.resize((width * pixel_size, height * pixel_size), Image.Resampling.NEAREST)

    img.save(output_path)
    print(f"Bild sparad som '{output_path}' ({width}x{height} rutor)")
    img.show()
    
# --- Exempel på användning ---
if __name__ == "__main__":
    # Exempelsträng (byt ut mot din inläsning från fil)
    with open("barcodes.txt", "r", encoding="utf-8") as f:
        long_string = "".join(line.strip() for line in f)
#    long_string = "roygbv?roygbv??roygbvroy?gbv" * 20
    
    # Skapar en kvadratisk bild där varje tecken är 15x15 pixlar stor
    string_to_image(long_string, output_path="fargkarta.png", width = 1861, pixel_size=15)
    
