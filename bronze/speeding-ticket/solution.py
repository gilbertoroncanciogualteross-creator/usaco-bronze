# 1. How do I need this input?

# La primera linea del input van a ser dos letras: N y M.

# N va a representar en cuantos segmentos se encuentra dividida la carretera.
# M va a representar cuantos segmentos tiene el recorrido de bessie.

# 2. What do I need to keep track of between steps?

# Necesito llevar el control de lo maximo que recorre Bessie estando encima
# del limite de velocidad.

# 3. What happens on each step?

# En cada posición i: resto bessie[i] - limits[i], y si ese
# resultado es mayor que el máximo que llevo, lo reemplazo.

# 4. What exactly do I print?

# I print one number: the max amount over. My tracker starts at 0.

# Read the first line, get N and M

limits = []
N, M = input().split()
 
N = int(N)
M = int(M)

for i in range(N):
    line = input().split()
    length = int(line[0])
    speed = int(line[1])

    limits += [speed] * length

bessie = []
for i in range(M):
    line = input().split()
    length = int(line[0])
    speed = int(line[1])

    bessie += [speed] * length

max_over = 0

for i in range(100):
    difference = bessie[i] - limits[i]
    if difference > max_over:
        max_over = difference

print(max_over)