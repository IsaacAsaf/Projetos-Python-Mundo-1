real = float(input('Quantos R$ você tem na carteira? R$'))
dolar = real / 5.36
euro = real / 6.24
print('Com R${:.2f} você poderá ter US${:.2f}'.format(real, dolar))
print('Com R${:.2f} você poderá ter €{:.2f}'.format(real, euro))
