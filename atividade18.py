# Crie um dicionário chamado notas com as chaves: Matemática, Português, História. Atribua valores (notas) e exiba a média.

notas = {
    "Matemática": float(input("Digite sua Nota de Matemática: ")),
    "Português": float(input("Digite sua Nota de Português: " )),
   "História": float(input("Digite sua Nota de História: "))
}

média = notas["Matemática"] + notas["Português"] + notas["História"] / 3

print("Suas notas de Matemática, Português e História são, respectivamente:", notas)
print("A média de suas três notas é:", média)
