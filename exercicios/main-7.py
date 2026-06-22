idade = int(input("qual sua idade?:"))

if idade <= 11:
    print("Recomendado: Animação e Aventura infantil.")
elif idade >= 12 and idade <=17:
    print("Recomendado: Ação e Ficção Científica teen.")
elif idade >= 18:
    print("Recomendado: Suspense, Terror e Ação adulta.")
