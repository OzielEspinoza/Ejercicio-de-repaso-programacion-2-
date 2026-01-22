def capturar_calificaciones(base_datos):
    print("\n--- CAPTURA DE CALIFICACIONES ---")
    nombre = input("Ingresa el nombre del alumno: ").strip().title()
    
    if nombre not in base_datos:
        base_datos[nombre] = {}
    
    while True:
        materia = input("Nombre de la materia (o escribe 'salir' para terminar): ").strip()
        
        if materia.lower() == 'salir':
            break
        
        while True:
            try:
                calificacion = float(input(f"Calificación para {materia} (1-100): "))
                if 1 <= calificacion <= 100:
                    break
                else:
                    print("Error: La calificación debe estar entre 1 y 100.")
            except ValueError:
                print("Error: Por favor ingresa un número válido.")
        
        base_datos[nombre][materia] = calificacion
        print(f"--> Registrado: {materia}: {calificacion}")
        
        continuar = input("¿Deseas agregar otra materia a este alumno? (s/n): ").lower()
        if continuar != 's':
            break

def imprimir_boleta(base_datos):
    print("\n--- BOLETA DE CALIFICACIONES FINALES ---")
    
    if not base_datos:
        print("No hay alumnos registrados aún.")
        return

    for alumno, materias in base_datos.items():
        print(f"\nAlumno: {alumno}")
        print("-" * 30)
        
        suma_calificaciones = 0
        total_materias = len(materias)
        
        if total_materias == 0:
            print("  No tiene materias registradas.")
            continue

        for materia, calif in materias.items():
            print(f"  - {materia}: {calif}")
            suma_calificaciones += calif
        
        promedio = suma_calificaciones / total_materias
        print("-" * 30)
        print(f"  Total de materias: {total_materias}")
        print(f"  PROMEDIO FINAL: {promedio:.2f}")

def main():
    alumnos_db = {} 
    
    while True:
        print("\n" + "="*30)
        print(" SISTEMA DE CONTROL ESCOLAR")
        print("="*30)
        print("1. Capturar calificaciones")
        print("2. Imprimir boletas finales")
        print("3. Salir")
        
        opcion = input("Selecciona una opción: ")
        
        if opcion == '1':
            capturar_calificaciones(alumnos_db)
        elif opcion == '2':
            imprimir_boleta(alumnos_db)
        elif opcion == '3':
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida, intenta de nuevo.")

if __name__ == "__main__":
    main()