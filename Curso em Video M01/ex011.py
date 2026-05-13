largura = float(input('Informe a largura: '))
altura = float(input('Informe a altura: '))

area = largura * altura
tinta = area / 2

print(f'Sua parede tem {largura}x{altura} e uma area de {area}m2')
print(f'Você vai precisar de {tinta:.0f}l de tinta.')