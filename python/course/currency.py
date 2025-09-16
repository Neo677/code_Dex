pesos = int(input('What do you have left in pesos? '))
soles = int(input('What do you have left in soles? '))
reais = int(input('What do you have left in reais? '))

pesos_value = 0.00025
soles_value = 0.28
reais_value = 0.18

pesos = pesos * pesos_value
soles = soles * soles_value
reais = reais * reais_value

total = pesos + soles + reais

print(total)