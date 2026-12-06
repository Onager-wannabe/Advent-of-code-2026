with open("forest.txt", "r", encoding="utf-8") as f:
    grid = [row.rstrip("\n") for row in f]


n_rows = len(grid)
n_cols = len(grid[0]) if n_rows > 0 else 0
n_squares = 0

max_k = min(n_rows, n_cols)

for k in range(1, max_k):
    for r in range(n_rows - k):
        for c in range(len(grid[r]) - k): 
            ch = grid[r][c]
        
           
            if (ch == '#' and ch == grid[r][c + k] and    
                ch == grid[r + k][c] and     
                ch == grid[r + k][c + k]):   
            
                print(f"Square of'{ch}' found row {r}, ool {c}!")
                n_squares += 1
                
print(n_squares)
n_squares = 0

points = {
    (r, c)
    for r in range(n_rows)
    for c in range(n_cols)
    if grid[r][c] == '#'
}


for r, c in points:
    for dr in range(n_rows- r):
        for dc in range(1, n_cols - c):
            p2 = (r + dr, c + dc)
            p3 = (r + dc, c - dr)
            p4 = (r + dr + dc, c + dc - dr)
            
            if p2 in points and p3 in points and p4 in points:
                n_squares += 1

print(n_squares)
