#cria um programa no qual verifica se um termo existe dentro de uma variavel e se os caracteres estao em maiusculo esta em maiusculo

string1 = "PAO COM OVO"

x = string1.isupper()
y = "pao" in string1

print (f"a senha esta em maiusculo {x}")
print (f"o termo pao esta na senha? {y}")
