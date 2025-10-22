#Exercício 4: Sistema de Verificação
#Instruções:
#1. Armazene a idade de uma pessoa
#2. Verifique se é maior de idade (≥18)
#3. Verifique se é idoso (≥65)
#4. Verifique se é adolescente (entre 13 e 17)
#5. Exiba os resultados de todas as verificações

idade_pessoa = 28
maior_idade = 18
idade_idoso = idade_pessoa >=65
idade_adolescente = idade_pessoa >= 12 and idade_pessoa <=17

print(f"Idade da pessoa: {idade_pessoa}")
print(f"Maior idade: {maior_idade}")
print(f"Idoso: {idade_idoso}")
print(f"Adolescente: {idade_adolescente}")