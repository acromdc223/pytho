print("primer numero")
numero1 = float(input(">"))

print("segundo numero:")
numero2 = float(input(">"))

suma = numero1 + numero2

resta = numero1 - numero2

multpl = numero1 * numero2

 if numero2 != 0:
 divi = numero1 / numero2
 else:
   divi ="esta indefinido"
   modulo = "esta indefinido"
   
   potencia = numero1  ** numero2

print(f"""
      suma {suma}
      resta {resta}
      multiplicacion {multpl}
      division {divi}
      """)