import random


def ruleta(num_tiradas=1000):
    rojos = {1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36}
    docena1 = docena2 = docena3 = 0
    
    cant_par = 0
    cant_impar = 0
    cant_ceros = 0
    cant_rojos = cant_negros = 0

    for _ in range(num_tiradas):
        nro = random.randint(0, 36)
        if nro == 0:
            cant_ceros += 1
        else:
            if nro % 2 == 0:
                cant_par += 1
            else:
                cant_impar += 1
            if nro in rojos:
                cant_rojos += 1
            else:
                cant_negros += 1
            if 1 <= nro <= 12:
                docena1 += 1
            elif 13 <= nro <= 24:
                docena2 += 1
            elif 25 <= nro <= 36:
                docena3 += 1
    
    return {
        "pares": cant_par,
        "impares": cant_impar,
        "docena1": docena1,
        "docena2": docena2,
        "docena3": docena3,
        "porcentaje_ceros": round(cant_ceros / num_tiradas * 100, 2),
        "rojos": cant_rojos,
        "negros": cant_negros
    }