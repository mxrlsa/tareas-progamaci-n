matematicas-tarea_8.py

# %% [markdown]
"""
---
title: "Matemáticas I - Tarea 8"
author: "Mariana Marlene Anguiano Morales"
jupyter: python3
---
"""

# %% Problema 1: Factoriales
print("\nProblema 1: Factoriales")
from math import factorial
print(factorial(6) // (factorial(3) * factorial(3)))

# %% Problema 2: Factoriales grandes
print("\nProblema 2: Factoriales grandes")
from math import factorial
a = factorial(400) / (factorial(20) * factorial(380))
b = factorial(390) / (factorial(370) * factorial(50))
c = (factorial(543) - factorial(539)) / factorial(540)
print(f"{a:.7E}")
print(f"{b:.7E}")
print(f"{c:.7f}")

# %% Problema 3: División de factoriales
print("\nProblema 3: División de factoriales")
from math import factorial
print(factorial(23) // factorial(21))

# %% Problema 4: Placas de automóvil
print("\nProblema 4: Placas de automóvil")
print(10**2 * 26**3 * 10**2)

# %% Problema 5: Examen de 19 preguntas
print("\nProblema 5: Examen de 19 preguntas")
print(2**19)

# %% Problema 6: Torneo de tenis
print("\nProblema 6: Torneo de tenis")
jugadores = 969
print(jugadores - 1)  # cada partido elimina a 1 jugador

# %% Problema 7: Pasta y salsa
print("\nProblema 7: Pasta y salsa")
print(5 * 2)  # opción C

# %% Problema 8: Cuadrados y discos
print("\nProblema 8: Cuadrados y discos")
print(4 * 2)  # opción D

# %% Problema 9: Examen de 8 preguntas
print("\nProblema 9: Examen de 8 preguntas")
print(2**8)

# %% Problema 10: Libros en un estante
print("\nProblema 10: Libros en un estante")
from math import perm
print(perm(6, 2) * perm(6, 3))

# %% Problema 11: Números de identificación
print("\nProblema 11: Números de identificación")
total = 26 * 10**3
print(total)
print("Yes" if total >= 310 else "No")

# %% Problema 12: Dado lanzado 5 veces
print("\nProblema 12: Dado lanzado 5 veces")
print(6**5)  # todas
print(3**5)  # solo pares
print(6**3)  # 1.º, 3.º y 4.º iguales

# %% Problema 13: Capitán y alternos
print("\nProblema 13: Capitán y alternos")
from math import comb
print(29 * comb(28, 2))

# %% Problema 14: Números de cuatro dígitos
print("\nProblema 14: Números de cuatro dígitos")
n = range(1000, 10000)
print(sum(len(set(str(x))) == 4 for x in n))   # a) dígitos distintos
print(sum(x % 5 == 0 and x % 7 != 0 for x in n))  # b) entre 5, no entre 7
print(sum(x % 2 == 0 for x in n))               # c) pares
print(sum(x % 35 == 0 for x in n))              # d) entre 5 y 7

# %% Problema 15: Letras H y T
print("\nProblema 15: Letras H y T")
from math import comb
print(comb(8, 2))

# %% Problema 16: Canicas
print("\nProblema 16: Canicas")
from math import factorial
print(factorial(11) // (factorial(5) * factorial(3) * factorial(3)))  # a)
print(factorial(11))  # b)

# %% Problema 17: Carrera de 8 corredores
print("\nProblema 17: Carrera de 8 corredores")
from math import factorial
print(factorial(8))

# %% Problema 18: Libros en un librero
print("\nProblema 18: Libros en un librero")
from math import factorial
print(factorial(8))                                # a)
print(factorial(3) * factorial(4) * factorial(3))  # b)
print(factorial(6) * factorial(3))                 # c)

# %% Problema 19: Liga de béisbol
print("\nProblema 19: Liga de béisbol")
from math import comb
print(comb(8, 2) * 10)

# %% Problema 20: Subconjuntos con la letra A
print("\nProblema 20: Subconjuntos con la letra A")
from math import comb
print(comb(6, 3))

# %% Problema 21: Contratar 2 personas
print("\nProblema 21: Contratar 2 personas")
from math import comb
print(comb(5, 2))

# %% Problema 22: Elegir CDs
print("\nProblema 22: Elegir CDs")
from math import comb
print(comb(10, 4))

# %% Problema 23: Palabras con A, B y C
print("\nProblema 23: Palabras con A, B y C")
from math import comb
print(sum(comb(6, k)**3 for k in range(7)))

# %% Problema 24: Equipo de agentes
print("\nProblema 24: Equipo de agentes")
from math import comb
print(comb(8, 2) * comb(17, 7))
print(comb(25, 9) - comb(17, 9))  # al menos 1 de Control

# %% Problema 25: Alineaciones de béisbol
print("\nProblema 25: Alineaciones de béisbol")
from math import perm
total = perm(16, 9)
print(total)
print(total // (9 * 133))

# %% Problema 26: 3 corazones y 2 tréboles
print("\nProblema 26: 3 corazones y 2 tréboles")
from math import comb
print(comb(13, 3) * comb(13, 2) * comb(26, 2))

# %% Problema 27: Invitar amigos
print("\nProblema 27: Invitar amigos")
from math import comb
print(comb(12, 3))

# %% Problema 28: Impresoras
print("\nProblema 28: Impresoras")
from math import comb
print(comb(44, 2))
print(comb(38, 2))

# %% Problema 29: 2 reyes y 2 reinas
print("\nProblema 29: 2 reyes y 2 reinas")
from math import comb
print(comb(4, 2) * comb(4, 2) * comb(44, 3))

# %% Problema 30: Pizzas
print("\nProblema 30: Pizzas")
from math import comb
print(comb(16, 3))

# %% Problema 31: Subconjuntos (palomar)
print("\nProblema 31: Subconjuntos (palomar)")
from math import ceil
subconjuntos = 2**4
print(3 * subconjuntos + 1)
print(ceil(81 / subconjuntos))

# %% Problema 32: Cumpleaños (palomar)
print("\nProblema 32: Cumpleaños (palomar)")
from math import ceil
print(ceil(48 / 12))
print(7 * 365 + 1)

# %% Problema 33: Pelotas (palomar)
print("\nProblema 33: Pelotas (palomar)")
print(8 + 3)
print(2 * 2 + 1)

# %% Problema 34: Unión de dos conjuntos
print("\nProblema 34: Unión de dos conjuntos")
print(30 + 20 - 6)

# %% Problema 35: Unión de tres conjuntos
print("\nProblema 35: Unión de tres conjuntos")
print(100 + 200 + 300 - 10 - 15 - 20 + 5)

# %% Problema 36: Gustos de comida
print("\nProblema 36: Gustos de comida")
print(330 - (120 + 210 + 220) + (60 + 75 + 100))

# %% Problema 37: Unión de cuatro conjuntos
print("\nProblema 37: Unión de cuatro conjuntos")
from math import comb
print(4*98 - comb(4, 2)*49 + comb(4, 3)*23 - 2)

# %% Problema 38: Soneto
print("\nProblema 38: Soneto")
verbo, adjetivo, ambos, lineas = 12, 7, 6, 16
print(verbo - ambos)
print(adjetivo - ambos)
print(lineas - (verbo + adjetivo - ambos))

# %% Problema 39: Diagrama de Venn
print("\nProblema 39: Diagrama de Venn")
solo_a, solo_b, solo_c = 6, 6, 8
ab, ac, bc = 14, 6, 11   # solo dos conjuntos
abc, fuera = 5, 18
print(solo_a + ab + ac + abc)   # A
print(solo_b + ab + bc + abc)   # B
print(solo_c + ac + bc + abc)   # C
print(solo_a + solo_b + solo_c + ab + ac + bc + abc + fuera)  # U
print(solo_b)   # complemento de (B' ∪ A ∪ C)
print(fuera)    # complemento de (A ∪ B ∪ C)

# %% Problema 40: Cálculo y discretas
print("\nProblema 40: Cálculo y discretas")
print(324 + 217 - 181)

# %% Problema 41: Bicicleta o auto
print("\nProblema 41: Bicicleta o auto")
print(217 + 97 - 18)

# %% Problema 42: iPhone o iPad
print("\nProblema 42: iPhone o iPad")
print(180 + 69 - 16)

# %% Problema 43: Biólogos
print("\nProblema 43: Biólogos")
print(1088 - (267 + 77 - 24))

# %% Problema 44: Matemáticas y filosofía
print("\nProblema 44: Matemáticas y filosofía")
print(592 - (28 + 22 - 3))
print(28 - 3)

# %% Problema 45: Nintendo
print("\nProblema 45: Nintendo")
print(90 + 216 - 2 * 23)

# %% Problema 46: Música
print("\nProblema 46: Música")
print(1000 - (299 + 355 + 146 - 131 - 61 - 33 + 18))
print(355 - 33)

# %% Problema 47: Boletín
print("\nProblema 47: Boletín")
print(1000 - (697 + 514 - 303))
print(514 - 303)

# %% Problema 48: Funciones uno a uno
print("\nProblema 48: Funciones uno a uno")
from itertools import permutations
funciones = list(permutations([-9, -8, -7, -6]))
print(sum(f[0] == -8 for f in funciones))
print(sum(f[0] != -8 for f in funciones))

# %% Problema 49: Código de bóveda
print("\nProblema 49: Código de bóveda")
from math import perm
total = 26**6 * 10**4
print(total)
print(perm(26, 6) * perm(10, 4))  # sin repetir
print(perm(25, 5) * perm(9, 3))   # Z y 4 fijos
print(f"1/{total}")               # probabilidad

# %% Problema 50: ADN
print("\nProblema 50: ADN")
from math import comb
print(4**20)
print(20 * 3)
print(comb(20, 2) * 3**2)