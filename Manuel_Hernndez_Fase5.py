# =====================================================================
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Estudiante: Manuel Enrique Hernández Pintó
# Problema 1: Evaluación de Compromiso de Sesiones Digitales
# Paradigma: Programación Estructurada
# =====================================================================

def clasificar_compromiso(duracion, clics):
    """
    Función encargada de la lógica de negocio para evaluar una sesión.
    Clasifica el compromiso en Alto, Bajo o Medio según reglas específicas.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def generar_informe(matriz_sesiones):
    """
    Función que recorre la matriz, procesa los datos y muestra el informe final.
    """
    print("\n=========================================")
    print("   INFORME DE COMPROMISO DE CLIENTES     ")
    print("=========================================")
    print(f"{'ID Cliente':<15}{'Clasificación':<15}")
    print("-----------------------------------------")
    
    # Recorrido de la matriz fila por fila
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        
        # Llamado al módulo de lógica de negocio
        compromiso = clasificar_compromiso(duracion, clics)
        
        # Salida formateada de datos
        print(f"{id_cliente:<15}{compromiso:<15}")
    print("=========================================\n")

def main():
    """
    Función principal que coordina la ejecución del programa.
    """
    # R1 & Datos iniciales: Matriz con 5 sesiones de ejemplo [ID, Duración, Clics]
    sesiones = [
        ["C001", 200, 10],  # Cumple Alto (>180 y >8)
        ["C002", 45, 5],    # Cumple Bajo (<60)
        ["C003", 120, 5],   # Cae en Medio (Cualquier otro caso)
        ["C004", 300, 2],    # Cumple Bajo (<3 clics)
        ["C005", 150, 9]    # Cae en Medio
    ]
    
    # Ejecución del módulo del informe
    generar_informe(sesiones)

# Punto de entrada estándar para scripts de Python
if __name__ == "__main__":
    main()

