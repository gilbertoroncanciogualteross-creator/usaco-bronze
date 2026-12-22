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

# Worked out: the two lists cut the road at different points, so
# segment i of one does NOT pair with segment i of the other.
# Sample traced by hand: answer 5 = 40 - 35, at miles 60-90.
# todo: questions 3 and 4, then code.

