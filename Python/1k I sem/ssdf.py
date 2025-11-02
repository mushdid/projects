n = int(input())
arr = [[0 if i == j or i == n - 1 - j else 1 for j in range(n)] for i in range(n)]
print(*arr, sep='\n')