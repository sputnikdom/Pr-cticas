#main.py
from funciones import *
def main(secuenciaUsuario):
    if secuenciaUsuario:
        contador = contar_nucleotidos(secuenciaUsuario)
        porcentaje = calcular_gc(contador)
        numero_nucleotidos=longitud_secuencia(secuenciaUsuario)
        obtener_estadísticas(contador,porcentaje,numero_nucleotidos)
        guardar_resultados(secuenciaUsuario,contador,porcentaje,numero_nucleotidos)
        
main(validar_secuencia())
