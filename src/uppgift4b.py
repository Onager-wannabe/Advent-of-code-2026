from itertools import product
import fnmatch

bar1 = "rgbrgbrgbr"
bar2 = "?rv"
bar3 = "o??v???y"
bar4 = "??bg?v??"
bar5 = "??b?????"
bar6 = "???"

n_instructions = 1

colors = ['r', 'o', 'y', 'g', 'b', 'v']

found = False

def get_sequences(k: int, colors: list[str] | None = None) -> list[tuple[str, ...]]:
    if colors is None:
        colors = ["r", "o", "y", "g", "b", "v"]
    return list(product(colors, repeat=k))

def get_colors(s: str) -> list[str,...]:
    x = []
    for k in colors:
        if k in s:
            x.append(k)
    if not x:
        x.append(colors[0]) 
    return x

#barcode = bar6
def generate_pattern(s: str, l: int) -> str:
    x = ""
    for k in range(l):
        x += s[k % len(s)]
    #print(x)
    return x    

total_instructions = 0
    
with open("barcodes.txt", "r", encoding="utf-8") as f:
    
        barcode = "".join(line.strip() for line in f)
        print(len(barcode))
        my_colors = get_colors(barcode)       
        found = False
        n_instructions = 0
        
        while n_instructions < len(barcode) and not found:
        
            n_instructions += 1        
            instructions = get_sequences(n_instructions, my_colors)

            print(n_instructions, len(instructions))
            found = False
    
            for m in instructions:
                #print("".join(m))
                if fnmatch.fnmatch(generate_pattern("".join(m), len(barcode)), barcode):
                    found = True
                    #print(m)
                    break
        	    
        total_instructions += n_instructions
        
print(total_instructions)
