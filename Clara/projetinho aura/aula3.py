string1 = "aura"
string2 = "AURA"
string3 = " aura "
string4 = "super auruda da silva"

#se a fariavel é um texto ela é do tipo string
print (type(string1))

print (string1)

print (f"eu sou {string1}")

#funcoes da string
#o parentese é pra colocar infomacao
print (string1.upper()) #tudo maiuscula
print (string2.lower()) #tudo minuscula
print (string1.capitalize()) #primeira lertra maiuscula
print (string3.strip()) #tira os espacos extras
print (string4.replace("super", "mega")) #substitui termo
print (len(string4)) #fala a quantidade de caracteres (contando os espacos)


x = "auro" in string1  #verificar se o termo ta no trexo

print (x)

string5 = """linha1
linha2
linha3
linha4
"""

print (string5)


string6 = "\nlinha 1,\nlinha2,\nlinha3,\nlinha4. "


print (string6)

string7 = "auras"

y = string7.isupper() #verificar se é maiusculo os caracteres
print (y)
#o pyton ve linha por linha
