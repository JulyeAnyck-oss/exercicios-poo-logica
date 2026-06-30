from datetime import date

data_atual = date.today()

data_dia= int(input("qual seu dia de nascimento? " ))
data_mês= int(input("qual seu mês de nascimento? " ))
data_ano= int(input("qual seu ano de nascimento? " ))

def confirmar(data_dia, data_mês, data_ano):
    if data_dia > 31 or data_dia < 1:
        return "data inválida"
    elif data_mês > 12 or data_mês < 1:
        return "data inválida"
    elif data_ano < 1900 or data_ano > 2026:
        return "data inválida"
    else:
        confirmar = input(f"sua data de nascimento é {data_dia}/{data_mês}/{data_ano}? ")
        if confirmar == "sim":
            return "data confirmada"
        else:
           return "data não confirmada"
        

def data_nascimento_obj(data_dia, data_mês, data_ano):
    return date(data_ano, data_mês, data_dia)


def calcular_idade(data_nascimento_obj, data_atual):
    diferença = data_atual - data_nascimento_obj
    idade = diferença.days // 365
    return idade

confirmacao= confirmar(data_dia, data_mês, data_ano)

if confirmacao == "data confirmada":
    nasc = data_nascimento_obj(data_dia, data_mês, data_ano)
    idade = calcular_idade(nasc, data_atual)
    print(f"sua idade aproximada é {idade} anos")
else:
    print("data não confirmada, não é possível calcular a idade") 