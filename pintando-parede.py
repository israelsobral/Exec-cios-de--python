largura = float(input('Largura da parede: '))
altura = float(input('Altura da parede: '))
area = largura * altura
tinta = area / 2
print('Sua parede tem a dimensão de {} x {} e sua área é de {:.2f} m\u00B2. \nPara pintar essa parede, você precisará de {:.2f} L de tinta.'.format(largura, altura, area, tinta))
