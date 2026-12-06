string1 = "Essa maçã é bem grande"

print(type(string1))

print(string1)

print(f"Nossa {string1}.")

#######################################
###       FUNÇÕES DAS STRINGS       ###
#######################################

print(string1.upper())

string2 = "QUALQUER TEXTO"

print(string2.lower())

string3 = "fiz a prova e acho que reprovei."

print(string3.capitalize())

string4 = " fiz a prova e acho que reprovei "

print(string4.strip())

print(string1.replace("grande", "pequena"))

print(len(string1))

x = "maçã" in string1

print(x)

x = "maça" in string1

print(x)

string5 = """Linha 1,
linha 2,
linha 3,
linha 4.
"""

print(string5)

string6 = "\nLinha 1,\nlinha 2,\nlinha 3,\nlinha 4."

print(string6)

string7 = "TESTE"

y = string7.isupper()

print(f"O texto está em maiúsculo({y})")
