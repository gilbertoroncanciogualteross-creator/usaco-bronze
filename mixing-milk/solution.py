# 1. How do I read this input?

# La primera fila del input contiene dos enteros separados por un espacio, el primer entero va a 
# representar la capacidad c1 del primer bucket y el segundo entero va a representar la cantidad de
# leche m1 que se encuentra en el primer bucket. La segunda fila y la tercera son similares.

# 2. What do I need to keep track of between steps

# Debo mantener control sobre la cantidad de leche que va contener cada bucket despues de cada
# pour operation y debo asegurarme de que dicha cantidad cumpla con la capacidad que tiene dicho bucket.

# 3. What happens on each step?

# First pours bucket 1 into bucket 2, then bucket 2 into bucket 3, then bucket 3 into bucket 1, 
# then bucket 1 into bucket 2, and so on in a cyclic fashion, for a total of 100 pour operations

# 4. What exactly do I print?

# Three lines, giving the final amount of milk in each bucket after 100 pour operations. 

# 1. Read the Input

bucket_capacity = []
amount_of_milk = []

for i in range(3):
    c, m = input().split()
    bucket_capacity.append(int(c))
    amount_of_milk.append(int(m))

# 2. What I need to keep track of between steps

count = 0

while count != 100:

    #First Pour

    if amount_of_milk[1] + amount_of_milk[0] <= bucket_capacity[1]:
        amount_of_milk[1] += amount_of_milk[0]
        amount_of_milk[0] = 0

    # When one calculation depends on a value you're about to change, save it first.
    else:
        free_space = bucket_capacity[1] - amount_of_milk[1]
        amount_of_milk[0] -= free_space
        amount_of_milk[1] = bucket_capacity[1]

print(bucket_capacity)
print(amount_of_milk)