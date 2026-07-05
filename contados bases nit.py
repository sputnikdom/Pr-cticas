secuenciaADN=""

def porcentajeGC(secuenciaUsuario):
    secuenciaUsuario=secuenciaUsuario.upper()
    contadorA=0
    contadorG=0
    contadorC=0
    contadorT=0
    for i in secuenciaUsuario:
            if i=="A":
                contadorA+=1
            elif i=="G":
                contadorG+=1
            elif i=="C":
                contadorC+=1
            elif i=="T":
                contadorT+=1
    porcentaje=(((contadorG+contadorC)/(contadorA+contadorC+contadorG+contadorT))*100)
    print("Adenina:", contadorA)
    print("Guanina:", contadorG)
    print("Citosina:", contadorC)
    print("Timina", contadorT)
    print("PorcentajeGC:", porcentaje)
secuenciaADN=input("Inserte su secuencia de ADN: ")
porcentajeGC(secuenciaADN)