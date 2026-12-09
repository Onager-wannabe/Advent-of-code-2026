def find_minimal_cycle(text: str, wildcard: str = "?") -> str | None:
    n = len(text)
    
    for period in range(1, n + 1):
        template: list[str] = [wildcard] * period
        valid = True
        
        for i, char in enumerate(text):
            if char == wildcard:
                continue
            
            pos = i % period
            if template[pos] == wildcard:
                template[pos] = char
            elif template[pos] != char:
                # Krock! Två olika kända färger hamnade på samma plats i cykeln
                valid = False
                break
                
        if valid:
            return "".join(template)
            
    return None

# Exempel:
# Sekvensen "royg" upprepas, men vissa tecken är dolda med '?'
with open("barcodes.txt", "r", encoding="utf-8") as f:
    long_string = "".join(line.strip() for line in f)
#sample = "r?ygro?g?oygroy?"
result = find_minimal_cycle(long_string)
print(f"Minimal cykel (längd {len(result)}): {result}")  # royg
