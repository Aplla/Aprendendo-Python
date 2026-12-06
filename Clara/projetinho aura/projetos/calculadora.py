#essa calculadora será desenvolvida durante o aprendisado para colocar aprendisado em pratica

print ("calculando as 4 operacoes com 2 numeros\n")

# o "int" tranforma o bagulho em numero inteiro
# o "float" tranforma em numero com virgula
num1 = float(input("digite o primeiro numero"))
num2 = float(input("digite o segundo numero"))

soma = num1 + num2
subtr = num1 - num2
mult = num1 * num2
divi = num1 / num2

print(f"a soma dos numeros é = {round(soma)}")
print(f"a subitração dos numeros é = {round(subtr)}")
print(f"a multiplicação dos numeros é = {round(mult)}")
print(f"a divição dos numeros é = {round(divi)}")
