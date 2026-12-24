# 1. How do I need this input?

# La primera linea del input van a ser dos letras: N y M.

# N va a representar en cuantos segmentos se encuentra dividida la carretera.
# M va a representar que tan rapido va bessie.

# 2. What do I need to keep track of between steps?

# Necesito llevar el control de lo maximo que recorre Bessie estando encima
# del limite de velocidad.

# 3. What happens on each step?

# En cada posición i: resto bessie[i] - limits[i], y si ese
# resultado es mayor que el máximo que llevo, lo reemplazo.

# 4. What exactly do I print?

# I print one number: ______. My tracker starts at ______.

# Read the first line, get N and M

limits = []
N, M = input().split()
 
N = int(N)
M = int(M)

for i in range(N):
    line = input().split()
    first_number = int(line[0 ])
    second_number = int(line[1])

    limits += [second_number] * first_number

# print(input().split()[0])
print(limits)