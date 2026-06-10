# EXERCÍCIO — CÁLCULO DE SALÁRIO COM IMPOSTO

# Crie um programa em Python que calcule o valor do imposto
# e o salário final de uma pessoa após o desconto.

# O programa deve funcionar em duas etapas:

# 1) Primeiro, crie variáveis no código para:
#    - salário
#    - taxa de imposto
#    Depois calcule:
#    - valor do imposto
#    - salário final após desconto
#    Mostre todos os valores na tela.

salário = 2000
taxa_imposto = 12.0
valor_imposto = 30
valor_imposto = salário * taxa_imposto /100
resultado = valor_imposto 
salariofinal = 2000
print (resultado)


# 2) Em seguida, peça ao usuário que digite:
#    - seu salário
#    - a taxa de imposto
#   print ("Digite seu salário")
# salario = float(input())

# taxa ("Digite a taxa (%):")
taxa = float(input())

imposto = salário * (taxa/100)
salariofinal = salário - imposto

print ("RESULTADO")
print ("Salário: R$" + str (salário))
print("taxa: " + str(taxa) + "%")
print("Valor do imposto R$ " + str(imposto))
print("Salário final: R$" +str(resultado)) 

# Lembre-se que o input() retorna texto,
# então você deve converter os valores para número.

# Depois calcule novamente:
#    - valor do imposto
#    - salário final

# Por fim, mostre os resultados formatados na tela.
