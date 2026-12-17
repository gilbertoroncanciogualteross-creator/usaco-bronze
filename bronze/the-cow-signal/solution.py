# 1. How I read this Input?

# La primera linea del input incluira las letras M, N y K respectivamente, separadas
# Por espacios. 
# Las siguientes lineas del input seran igual a M, y cada una de ellas tendra una
# Longitud N. Todas estas lineas van a describir toda la señal.

# 2. What do I need to keep track of between steps

# Necesito llevar un control en las variables M, N y K, ademas del contenido de cada
# una de las lineas del output.

# 3. What happens on each step?

# En cada paso cada linea va a incrementar su tamano y sus caracteres tambien. 
# Por ejemplo si tenemos que N es 4 y K es 2, eso significa que cada linea resultante
# tendra un total de N * K caracteres. 
# Si M es 5, entonces el numero total de lineas sera M * K.
# Tomo una linea del input, la ensancho y la imprimo K veces antes de la siguiente.

# 4. What exactly do I print?

# Lo que debo imprimir exactamente es un total de M * K lineas, cada una con un total
# de  N * K caracteres, donde cada caracter que estaba en la linea original
# se multiplicara con K, para obtener un total de N * K caracteres.

signal = []
m, n, k = input().split()

m = int(m)
n = int(n)
k = int(k)

for x in range(m):
    signal.append(input())

for i in range(m):
    new_line = ""
    for j in signal[i]:
        new_line += j * k
    for _ in range(k):
        print(new_line)