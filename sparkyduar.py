def hitung_hog_rider(arena, sparky_row, sparky_col):
    n = len(arena)
    total_hog = 0
    
    directions = [
        (-1, 0),   
        (1, 0),    
        (0, -1),   
        (0, 1),    
        (-1, -1),  
        (-1, 1),   
        (1, -1),   
        (1, 1)     
    ]
    
    
    if arena[sparky_row][sparky_col] == 1:
        total_hog += 1
    
    
    for dr, dc in directions:
        row, col = sparky_row + dr, sparky_col + dc

        while 0<= row < n and 0 <= col < n:
            cell = arena[row][col]

            if cell == -1:
                break
            if cell == 1:
                total_hog += 1
            row += dr
            col += dc
    return total_hog
n, t = map (int, input().split())
na = []
for i in range(n):
    baris = list(map(int, input().split()))
    na.append(baris)

for i in range (t):
    a, b = map(int, input().split())
    hasil = hitung_hog_rider(na, a, b)
    print(hasil)