print('==================== C A L C U L O == S A L A R I A L ======================')
salario = float(input('Qual é o salário do funcionário? R$ '))
novo = salario + (salario * 15 / 100)
print('Um funcionário que ganhava R${:.2f}, com o aumento de 15% irá receber R${:.2f}'.format(salario, novo))
