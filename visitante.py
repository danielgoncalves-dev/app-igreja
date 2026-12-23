nome = input("Qual o nome do visitante? ")
print(f"Bem-vindo(a), {nome}!")
telefone = input("Qual o número de telefone do visitante? ")
print(f"Telefone cadastrado: {telefone}")
#o "f" avisa para trocar oque está entre chaves {} pelo valor da variável correspondente.
tem_whatsapp = input("Esse numero possui WhatsApp? (sim/não) ")
congrega = input("O visitante congrega em alguma igreja? (sim/não) ")
oracao = input("O visitante deseja receber oração? (sim/não) ")
print(f"whatsapp: {tem_whatsapp},| congrega: {congrega},| deseja oração: {oracao}")
