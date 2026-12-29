din = float(input('Quanto dinheiro você tem? R$ '))
dolar = din / 5.68
euro = din / 6.06
print('''Com R$ {} você pode comprar 
US$ {:.2f}
EUR {:.2f}'''. format(din, dolar,euro))
