0 == 0
1 == 10
2 == 15
3 == 20
4 == 40
5 == 30
6 == 35
7 == 25
8 == 10
9 == 15
10 == 10
11 == 15
12 == 10
13 == 15
14 == 15
15 == 15
16 == 15
17 == 15
18 == 15
19 == 10
20 == 15
21 == 10
22 == 15

print("Bienvenidos a este nuevo y bonito restaurante 🩷")
print("A continuación, te mostraré nuestro menú ⬇️")

print(f"""
      ¡Tenemos la opción de armar tu propia comida!, empezaremos por la entrada:
      🥖 Palitos de pan -- 1
      🍖 Croquetas de jamón -- 2
      🍥 Mini sushi rolls -- 3
       SIN ENTRADA -- 0
      """)
Entrada = int(input("Por favor, elige una sola opción y marca el número que aparece al frente de cada producto➡️ "))

print(f"""
      A continuación, te mostraremos nuestras opciones de proteína:
      🥩 Bistec de carne -- 4
      🍗 Pechuga gratinada -- 5
      🐟 Pescado frito -- 6
      🌮 Tacos de cordero -- 7
      """)
Proteína = int(input("Por favor, elige una sola opción y marca el número que aparece al frente de cada producto➡️ "))

print(f"""
      ¡Ahora es turno de escoger el acompañamiento!:
      🌽 Porción de maicitos -- 8
      🍟 Papas fritas -- 9
      🫛 Legumbres -- 10
      🥬 Ensalada -- 11
       SIN ACOMPAÑAMIENTO -- 0
      """)
Acompañamiento = int(input("Por favor, elige una sola opción y marca el número que aparece al frente de cada producto➡️ "))

print(f"""
      También te ofrecemos arroz:
      🍚 Arroz blanco -- 12
      🥥 Arroz de coco -- 13
      🍋 Arroz de limón -- 14
      🌽 Arroz de maíz -- 15
      🍘 Arroz integral -- 16
       SIN ARROZ -- 0
      """)
Arroz = int(input("Por favor, elige una sola opción y marca el número que aparece al frente de cada producto➡️ "))

print(f"""
      Para terminar, te tenemos varias opciones de postres:
      🍋‍🟩 Postre de limón -- 17
      🍓 Postre de frutos rojos -- 18
      🍨 Scoop de helado -- 19
      🍰 Patel de vainilla -- 20
      🍧 Raspado -- 21
      🧋 Malteada -- 22
       SIN POSTRE -- 0
      """)
Postre = int(input("Por favor, elige una sola opción y marca el número que aparece al frente de cada producto➡️ "))


print(f"""
      Te obsequiamos alguna de estas opciones gratis:
      ☕ Café
      🍵 Té
      🧉 Mate
      """)

Propina = float(input("Pon la cantidad de propina que deseas dejar➡️ "))

ComidaAPagar = (Entrada + Proteína + Acompañamiento + Arroz + Postre) 

Recibo = (ComidaAPagar + ((Propina/100)*ComidaAPagar))


print(f"""
      Costo de la comida: ${ComidaAPagar}
      Propina: {Propina}%
      Total a pagar: 💲""" +str(Recibo))