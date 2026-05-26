# ====================================================================
# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA
# Problema 1: Evaluación de Compromiso de Clientes
# ====================================================================

def clasificar_compromiso(duracion, clics):
    """
    Módulo (función) para calcular la clasificación de compromiso 
    de una sesión basándose en su duración y clics.
    """
    # Lógica de negocio según la guía del problema
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def generar_informe_sesiones(matriz_clientes):
    """
    Módulo encargado de recorrer la matriz de datos, invocar la 
    clasificación y mostrar el informe final en pantalla.
    """
    print("\n" + "="*45)
    print("      INFORME DE COMPROMISO DE CLIENTES")
    print("="*45)
    print(f"{'ID Cliente':<15}{'Clasificación Final':<20}")
    print("-"*45)
    
    # Recorrido de la matriz (Estructuras repetitivas y arreglos)
    for sesion in matriz_clientes:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        
        # Llamado al módulo de clasificación
        resultado = clasificar_compromiso(duracion, clics)
        
        # Salida formateada de datos
        print(f"{id_cliente:<15}{resultado:<20}")
        
    print("="*45 + "\n")

# Bloque principal del programa
if __name__ == "__main__":
    # Datos Iniciales: Matriz con 5 filas de datos (ID, Duración en s, Clics)
    datos_sesiones = [
        ["CLI-101", 200, 10],  # Alto (Duración > 180 y Clics > 8)
        ["CLI-102", 45, 5],    # Bajo (Duración < 60)
        ["CLI-103", 120, 5],   # Medio (Demás casos)
        ["CLI-104", 250, 2],    # Bajo (Clics < 3)
        ["CLI-105", 180, 9]    # Medio (Duración no es estrictamente > 180)
    ]
    
    # Ejecución de la solución
    generar_informe_sesiones(datos_sesiones)