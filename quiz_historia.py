# Materia: Informática
# Autor: Carlos Daniel Morales Aguilar
# Área: 1°
def quiz_Historia():
    """Quiz de Historia con 20 preguntas de opción múltiple."""
    
    # Preguntas y respuestas del quizz
    preguntas = [
        {
           "pregunta": "¿Qué fue la Guerra fría?",
            "opciones": ["A) Una guerra mundial con armas nucleares", "B) Un conflicto entre Estados Unidos y la URSS", "C) Una guerra de ideologías y poder sin combate directo", "D) Una guerra civil en Europa"],
            "respuesta_correcta": "C"
        },
        {
            "pregunta": "¿Qué bloques se enfrentaron en la Guerra fría?",
            "opciones": ["A) Capitalista y comunista", "B) Asiatico y Europeo", "C) Fascista y Democrático", "D) Nazi y Aliado"],
            "respuesta_correcta": "A"
        },
        {
            "pregunta": "¿Qué país encabezaba el bloque comunista?",
            "opciones": ["A) China", "B) Cuba", "C) Unión Soviética", "D) Alemania Oriental"],
            "respuesta_correcta": "C"
        },
        {
            "pregunta": "¿Qué organización militar creó EE. UU. en 1949?",
            "opciones": ["A) OTAN", "B) ONU", "C) OEA", "D) Pacto de Varsovia"],
            "respuesta_correcta": "A"
        },
        {
            "pregunta": "¿Qué organización militar fundó la URSS en 1955?",
            "opciones": ["A) Pacto de Varsovia", "B) OTAN", "C) Liga de Naciones", "D) UNESCO"],
            "respuesta_correcta": "A"
        },
        {
            "pregunta": "¿Qué fue la Crisis de los Misiles en 1962?",
            "opciones": ["A) La invasión de EE. UU. a Cuba", "B) La instalación de misiles soviéticos en Cuba", "C) La guerra entre EE. UU. y Alemania", "D) El derribo de un avión estadounidense"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Quién era el líder soviético en la Crisis de los Misiles?",
            "opciones": ["A) Stalin", "B) Jrushchov", "C) Gorbachov", "D) Lenin"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Quién era el presidente de EE. UU. durante la Crisis de los Misiles?",
            "opciones": ["A) Truman", "B) Kennedy", "C) Nixon", "D) Roosevelt"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Qué hizo EE. UU. frente a los misiles en Cuba?",
            "opciones": ["A) Bombardeó la isla", "B) Bloqueo naval", "C) Abandonó el Caribe", "D) Invadió Moscú"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Qué significó la construcción del Muro de Berlín en 1961?",
            "opciones": ["A) Separar Alemania en cuatro zonas", "B) Defender a Berlín del nazismo", "C) Dividir Berlín en oriental y occidental", "D) Crear una frontera con Polonia"],
            "respuesta_correcta": "C"
        },
        {
            "pregunta": "¿Qué país controlaba Berlín Oriental?",
            "opciones": ["A) Estados Unidos", "B) Francia", "C) Reino Unido", "D) Unión Soviética"],
            "respuesta_correcta": "D"
        },
        {
            "pregunta": "¿Cuál era el objetivo del Muro de Berlín?",
            "opciones": ["A) Evitar comercio con Occidente", "B) Evitar que los ciudadanos huyeran al lado capitalista", "C) Defender a Alemania del espionaje", "D) Proteger de ataques nucleares"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿En qué año cayó el Muro de Berlín?",
            "opciones": ["A) 1961", "B) 1979", "C) 1989", "D) 1991"],
            "respuesta_correcta": "C"
        },
        {
            "pregunta": "La caída del Muro de Berlín simbolizó…",
            "opciones": ["A) El inicio de la Guerra Fría", "B) El fin de la Guerra Fría", "C) El triunfo del nazismo", "D) El inicio de la Segunda Guerra Mundial"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Qué país fue clave en la Crisis de los Misiles además de EE. UU. y la URSS?",
            "opciones": ["A) China", "B) Alemania", "C) Cuba", "D) Corea del Norte"],
            "respuesta_correcta": "C"
        },
        {
            "pregunta": "¿Qué defendía el bloque capitalista?",
            "opciones": ["A) Capitalismo y democracia liberal", "B) Comunismo y dictadura", "C) Fascismo y militarismo", "D) Socialismo revolucionario"],
            "respuesta_correcta": "A"
        },
        {
            "pregunta": "¿Qué defendía el bloque comunista?",
            "opciones": ["A) Capitalismo y libre mercado", "B) Comunismo y socialismo", "C) Fascismo y expansión", "D) Democracia liberal"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Cómo afectó la Guerra Fría a países en desarrollo?",
            "opciones": ["A) No participaron en el conflicto", "B) Fueron anexados por la ONU", "C) Fueron escenario de guerras indirectas", "D) Se mantuvieron en paz total"],
            "respuesta_correcta": "C"
        },
        {
            "pregunta": "¿Qué nombre recibió la etapa de calma tras la Crisis de los Misiles?",
            "opciones": ["A) Plan Marshall", "B) Distensión", "C) Guerra de Corea", "D) Doctrina Truman"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Cuándo y cómo terminó la Guerra Fría?",
            "opciones": ["A) 1989, caida del Muro de Berlín", "B) 1991, disolución de la URSS", "C) 1995, con la integración europea", "D) 2000, la globalización"],
            "respuesta_correcta": "B"
        }
    ]
    
    puntuacion = 0
    total_preguntas =len(preguntas)
    
    print("=" * 50)
    print("📚 Quiz de Historia 📚")
    print("=" * 50)
    print(f"Responde las siguientes {total_preguntas} preguntas:")
    print( )
    
    # Iterar por cada pregunta
    for i, pregunta_data in enumerate(preguntas, 1):
        print(f"Pregunta {i}: {pregunta_data['pregunta']}")
        
        # Mostrar opciones
        for opcion in pregunta_data['opciones']:
            print(f"  {opcion}")

        # Obtener respuesta del usuario
        while True:
            respuesta = input("\nTu respuesta (A, B, C, D): ").upper().strip()
            if respuesta in ['A', 'B', 'C', 'D']:
                break
            else:
                print("Por favor, ingresa una opción válida (A, B, C, D)")

        # Verificar respuesta
        if respuesta == pregunta_data['respuesta_correcta']:
            print("✅ ¡Respuesta correcta!")
            puntuacion += 1
        else:
            print(f"❌ Respuesta incorrecta. La respuesta correcta era: {pregunta_data['respuesta_correcta']}")
        print("-" * 30)

    # Mostrar puntuación final
    porcentaje = (puntuacion / total_preguntas) * 100

    print("\n" + "=" * 50)
    print("📊 RESULTADOS FINALES")
    print("=" * 50)
    print(f"Respuestas correctas: {puntuacion}/{total_preguntas}")
    print(f"Porcentaje: {porcentaje:.1f}%")

    # Mensaje según el rendimiento
    if porcentaje >= 80:
        print("🏆 ¡Excelente! Tienes muy buenos conocimientos del tema")
    elif porcentaje >= 60:
        print("👍 ¡Bien! Tienes conocimientos sólidos")
    elif porcentaje >= 40:
        print("📚 Regular. Te recomiendo estudiar un poco más")
    else:
        print("💪 Necesitas repasar los conceptos básicos de historia")
            
# Función para ejecutar el quiz
def main( ):
    """Función principal para ejecutar el quiz de Historia."""
    try:
        quiz_Historia()
        
        # Preguntar si quiere repetir
        print("\n¿Quieres intentar de nuevo? (s/n): ", end="")
        repetir = input().lower().strip()
        
        if repetir == 's' or repetir == 'si':
            print("\n" * 2)
            main()
        else:
            print("\n¡Gracias por jugar ! 👋")
            
    except KeyboardInterrupt:
        print("\n\n¡Quiz Interrumpido! Hasta luego 👋")
    except Exception as e:
        print(f"\nOcurrió un error: {e}")
        
# Ejecutar el programa 
if __name__ == "__main__":
    main()