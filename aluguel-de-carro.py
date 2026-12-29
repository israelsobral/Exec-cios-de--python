dia = int(input('Quantos dias alugado? '))
km = float(input('Quantos km rodados? '))
carro = dia * 60
dist = km * 0.15
total = carro + dist
print('O total a pagar é de R$ {:.2f} '.format(total))
