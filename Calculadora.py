class Calculadora:
    def Somar(num1, num2):
        return num1 + num2
    
    def Subtrair(num1, num2):
        return num1 - num2
    
    def Multiplicar(num1, num2):
        return num1 * num2

    def Dividir(num1, num2):
        if num2 == 0:
            return "o número do divisor é inválido"
        else:
            return num1 / num2

    def VerificarNumeroPar(num):
        return num % 2 == 0    

    
    
