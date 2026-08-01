#funciones.py
def validar_secuencia():
    try:
        with open("gen AAT.txt","r") as archivo:
            secuencia=archivo.read().strip().upper()
    except FileNotFoundError:
        print("Error: el archivo no fue encontrado")
        return None
    else:
        if not secuencia:
            print("El archivo se encuentra vacío")
            return None
        elif secuencia: 
            bases=["A","C","T","G"]
            bases_invalidas=[]
            for base in secuencia:
                if base not in bases:
                    bases_invalidas.append(base)
            if bases_invalidas:
                print("La secuencia contiene bases inválidas que son:", bases_invalidas)
                return None
            else:
                print("La secuencia es válida")
                return secuencia
        
def contar_nucleotidos(secuencia):
    contadorA=0
    contadorT=0
    contadorC=0
    contadorG=0
    for base in secuencia:
        if base=="A":
            contadorA+=1
        elif base=="G":
            contadorG+=1
        elif base=="C":
            contadorC+=1
        elif base=="T":
            contadorT+=1
    bases={"A":contadorA,"G":contadorG,"C":contadorC,"T":contadorT}
    return bases

def longitud_secuencia(secuencia):
    return len(secuencia)
    
def calcular_gc(diccionario):
    porcentaje=((diccionario["G"]+diccionario["C"])/(diccionario["A"]+diccionario["C"]+diccionario["G"]+diccionario["T"]))*100
    return porcentaje

def obtener_estadísticas(contador,porcentaje,longitud):
    estadísticas={"Contador":contador,"Longitud":longitud,"GC":porcentaje}
    print("Conteo:",estadísticas["Contador"],"\nNúmero de nucleótidos:",estadísticas["Longitud"],"\nPorcentaje GC:",estadísticas["GC"])
    return estadísticas
   
def guardar_resultados(secuencia,contador,porcentaje,longitud):
    with open("resultados.txt","w") as archivo:
        archivo.write("Secuencia: ")
        archivo.write(secuencia)
        archivo.write("\nNucleótidos: ")
        archivo.write(str(contador))
        archivo.write("\nPorcentaje de GC: ")
        archivo.write(str(porcentaje))
        archivo.write("\nNúmero de nucleótidos: ")
        archivo.write(str(longitud))
