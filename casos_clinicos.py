# Casos clínicos para el simulador OH-TB
# Enfoque biopsicosocial y trabajo interdisciplinario

CASOS_CLINICOS = {
    "caso_1": {
        "id": "caso_1",
        "titulo": "El Sr. Carlos: Un enfoque biopsicosocial del consumo de alcohol",
        "categoria": "Alcohol",
        "dificultad": "Intermedia",
        "datos_paciente": {
            "nombre": "Carlos Mendoza",
            "edad": 45,
            "sexo": "Masculino",
            "contexto": "Carlos es un conductor de camión que trabaja largas jornadas. Vive solo desde su divorcio hace 3 años. Tiene dos hijos adolescentes que ve ocasionalmente. Sus amigos de trabajo suelen invitarle a tomar después del trabajo."
        },
        "motivo_consulta": "Carlos acude al centro de salud por primera vez en 5 años para un control general. El equipo de salud (médico, enfermera, técnico en enfermería) realiza una evaluación integral. Durante la entrevista inicial, menciona que 'a veces toma unas cervezas para relajarse después del trabajo' pero evita dar más detalles.",
        "etapas": [
            {
                "titulo": "Estableciendo la relación terapéutica",
                "dialogo_paciente": "La verdad es que no me gusta mucho venir al centro de salud. Solo vine porque mi hermana me insistió. Yo me siento bien, solo que a veces duermo mal y tengo un poco de presión alta, pero eso es normal a mi edad, ¿no?",
                "opciones": [
                    {
                        "texto": "Entiendo que no te guste venir al centro de salud, pero es importante que nos conozcamos como equipo. ¿Podrías contarme un poco más sobre tu rutina diaria y cómo te sientes últimamente?",
                        "retroalimentacion": "Excelente elección. Demuestras empatía, reconoces el trabajo en equipo y abres la puerta para una conversación más profunda sin ser invasivo.",
                        "puntuacion": 3
                    },
                    {
                        "texto": "Bueno, si tu hermana te trajo, debe ser por algo. ¿Qué te preocupa exactamente?",
                        "retroalimentacion": "Podrías mejorar. Aunque muestras interés, podrías ser más cálido, menos directo al inicio y reconocer el trabajo del equipo de salud.",
                        "puntuacion": 2
                    },
                    {
                        "texto": "Tienes razón, a tu edad es normal tener problemas. Vamos a hacerte unos exámenes rápidos y ya.",
                        "retroalimentacion": "No recomendable. Minimizas sus preocupaciones, no aprovechas la oportunidad para establecer una relación de confianza y no consideras la evaluación integral del equipo de salud.",
                        "puntuacion": 1
                    }
                ]
            },
            {
                "titulo": "Explorando el consumo de alcohol",
                "dialogo_paciente": "Bueno, después de un día largo de trabajo, me tomo 3 o 4 cervezas para relajarme. ¿Qué tiene de malo? Mis compañeros toman más que yo. Además, no bebo cuando manejo, eso sí que es peligroso.",
                "opciones": [
                    {
                        "texto": "Entiendo que el trabajo sea estresante. ¿Podrías contarme más sobre cuándo empezaste a tomar estas cervezas y cómo te sientes después?",
                        "retroalimentacion": "Muy buena elección. Explorar el contexto y las consecuencias sin juzgar permite una evaluación más completa.",
                        "puntuacion": 3
                    },
                    {
                        "texto": "Al menos no manejas borracho, eso es bueno. Pero 4 cervezas diarias es mucho, deberías reducir.",
                        "retroalimentacion": "Podrías mejorar. Aunque el mensaje es correcto, el tono es muy directo y puede generar resistencia.",
                        "puntuacion": 2
                    },
                    {
                        "texto": "Bueno, si tus amigos toman más, entonces no está tan mal. ¿Pero has notado algún problema con tu salud?",
                        "retroalimentacion": "No recomendable. Comparar con otros normaliza el consumo problemático y no aborda el tema de forma constructiva.",
                        "puntuacion": 1
                    }
                ]
            },
            {
                "titulo": "Identificando consecuencias y motivación",
                "dialogo_paciente": "La verdad es que últimamente me siento más cansado de lo normal, y mi presión sigue alta a pesar de los medicamentos. Mi hermana dice que es por el alcohol, pero yo creo que es por el estrés del trabajo. ¿Qué opina?",
                "opciones": [
                    {
                        "texto": "Es interesante que hayas notado esos cambios. ¿Te gustaría que exploremos juntos cómo el alcohol podría estar afectando tu presión y tu energía? Podríamos revisar algunas opciones para manejar el estrés.",
                        "retroalimentacion": "Excelente elección. Conectas sus síntomas con el consumo de alcohol de forma educativa y ofreces alternativas constructivas.",
                        "puntuacion": 3
                    },
                    {
                        "texto": "Tu hermana tiene razón, el alcohol sube la presión. Deberías dejar de tomar completamente.",
                        "retroalimentacion": "Podrías mejorar. Aunque la información es correcta, ser tan directo puede generar resistencia y no considera la complejidad del cambio.",
                        "puntuacion": 2
                    },
                    {
                        "texto": "El estrés del trabajo puede ser muy fuerte. ¿Has pensado en cambiar de trabajo o tomar vacaciones?",
                        "retroalimentacion": "No recomendable. Evitas abordar el tema del alcohol y no aprovechas la oportunidad educativa.",
                        "puntuacion": 1
                    }
                ]
            },
            {
                "titulo": "Evaluación integral del equipo de salud",
                "dialogo_equipo": "Entiendo que el trabajo sea estresante. Como parte de tu evaluación integral, necesitamos revisar varios aspectos de tu salud. ¿Te parece bien que conversemos sobre tu alimentación, actividad física y también sobre el consumo de alcohol?",
                "opciones": [
                    {
                        "texto": "Perfecto, me parece bien. Quiero que me ayuden a estar más saludable. ¿Qué más necesitan saber?",
                        "retroalimentacion": "Excelente respuesta del paciente. Muestra apertura y disposición para la evaluación integral.",
                        "puntuacion": 3
                    },
                    {
                        "texto": "Bueno, si es necesario. Pero creo que solo necesito medicamentos para la presión.",
                        "retroalimentacion": "Respuesta parcial. El paciente acepta pero aún no reconoce la importancia del enfoque integral.",
                        "puntuacion": 2
                    },
                    {
                        "texto": "No creo que sea necesario tanto. Solo quiero que me den algo para dormir mejor.",
                        "retroalimentacion": "Respuesta limitada. El paciente no reconoce la importancia de la evaluación integral del equipo de salud.",
                        "puntuacion": 1
                    }
                ]
            },
            {
                "titulo": "Promoviendo el cambio",
                "dialogo_paciente": "Mire, yo sé que no debería tomar tanto, pero es difícil. Después de 12 horas manejando, necesito algo para relajarme. ¿Qué más puedo hacer?",
                "opciones": [
                    {
                        "texto": "Entiendo que sea difícil cambiar hábitos. Como equipo de salud, podemos ayudarte con diferentes estrategias. ¿Te gustaría que exploremos juntos algunas alternativas para relajarte? Podríamos empezar con pequeños cambios, como reducir a 2 cervezas y probar otras actividades que te ayuden a desestresarte.",
                        "retroalimentacion": "Excelente elección. Reconoces la dificultad del cambio, enfatizas el trabajo en equipo, ofreces alternativas específicas y propones un enfoque gradual y realista.",
                        "puntuacion": 3
                    },
                    {
                        "texto": "Tienes que ser más fuerte y dejar de tomar. Tu salud está en riesgo.",
                        "retroalimentacion": "Podrías mejorar. Aunque la preocupación es válida, el enfoque es muy autoritario, no considera la complejidad del cambio de hábitos y no menciona el apoyo del equipo.",
                        "puntuacion": 2
                    },
                    {
                        "texto": "Bueno, si es solo para relajarte, podrías probar con vino en lugar de cerveza, que es más saludable.",
                        "retroalimentacion": "No recomendable. Sugerir cambiar un tipo de alcohol por otro no aborda el problema de fondo, puede ser confuso y no considera el enfoque integral del equipo.",
                        "puntuacion": 1
                    }
                ]
            }
        ],
        "resumen": {
            "descripcion": "Carlos Mendoza, un conductor de 45 años, presenta un patrón de consumo de alcohol que, aunque no es extremo, puede estar afectando su salud cardiovascular y su bienestar general. Este caso demuestra la importancia del modelo biopsicosocial y el trabajo interdisciplinario en salud.",
            "aprendizajes": [
                "Establecer una relación de confianza reconociendo el trabajo del equipo de salud",
                "Explorar el contexto social, laboral y familiar del paciente desde una perspectiva integral",
                "Conectar síntomas físicos con hábitos de vida de forma educativa y holística",
                "Ofrecer alternativas constructivas y realistas para el cambio considerando múltiples factores",
                "Trabajar de forma colaborativa con otros profesionales de la salud"
            ],
            "sugerencias": [
                "Modelo biopsicosocial: Practicar la evaluación integral considerando factores biológicos, psicológicos y sociales del paciente.",
                "Trabajo interdisciplinario: Desarrollar habilidades para colaborar efectivamente con médicos, enfermeras, nutricionistas, psicólogos y otros profesionales.",
                "Educación en salud: Practicar cómo explicar los efectos del alcohol en la presión arterial y la energía de forma clara y comprensible.",
                "Estilos de vida saludables: Desarrollar estrategias integrales para manejar el estrés laboral sin recurrir al alcohol, incluyendo ejercicio, técnicas de relajación, apoyo social y hobbies.",
                "Comunicación efectiva: Aprender a abordar temas sensibles sin generar resistencia, usando un tono empático y no juzgador, reconociendo el rol del equipo de salud.",
                "Intervenciones breves: Practicar cómo realizar consejería breve sobre alcohol en consultas de rutina, aprovechando las oportunidades educativas que surgen naturalmente y coordinando con otros profesionales."
            ]
        }
    },
    
    "caso_2": {
        "id": "caso_2",
        "titulo": "La Sra. María: Consumo de tabaco y salud cardiovascular",
        "categoria": "Tabaco",
        "dificultad": "Intermedia",
        "datos_paciente": {
            "nombre": "María González",
            "edad": 52,
            "sexo": "Femenino",
            "contexto": "María es una profesora de enseñanza media que fuma desde los 18 años. Tiene dos hijos adultos y está casada. Su esposo también fuma. Últimamente se ha sentido más cansada y tiene tos persistente."
        },
        "motivo_consulta": "María acude al centro de salud por una tos persistente de 3 semanas y sensación de falta de aire. El equipo de salud (médico, enfermera, técnico en enfermería) realiza una evaluación integral. Durante la entrevista, menciona que fuma 'solo unos 10 cigarrillos al día' y que 'no es tanto comparado con otros'.",
        "etapas": [
            {
                "titulo": "Estableciendo la relación terapéutica",
                "dialogo_paciente": "Hola, vengo por esta tos que no se me quita. Creo que es por el cambio de clima. Mi esposo dice que debería venir al médico, pero yo creo que es algo pasajero. ¿Qué opinan?",
                "opciones": [
                    {
                        "texto": "Entiendo tu preocupación por la tos. Como equipo de salud, es importante que evaluemos todos los factores que pueden estar afectando tu salud respiratoria. ¿Podrías contarme más sobre cuándo empezó la tos y qué otros síntomas has notado?",
                        "retroalimentacion": "Excelente elección. Demuestras empatía, reconoces el trabajo en equipo y abres la puerta para una evaluación integral de la salud respiratoria.",
                        "puntuacion": 3
                    },
                    {
                        "texto": "Bueno, si tu esposo te trajo, debe ser por algo. ¿Cuánto tiempo llevas con la tos?",
                        "retroalimentacion": "Podrías mejorar. Aunque muestras interés, podrías ser más cálido y reconocer el trabajo del equipo de salud.",
                        "puntuacion": 2
                    },
                    {
                        "texto": "La tos puede ser por muchas cosas. Vamos a hacerte unos exámenes y ya.",
                        "retroalimentacion": "No recomendable. Minimizas sus preocupaciones y no aprovechas la oportunidad para una evaluación integral.",
                        "puntuacion": 1
                    }
                ]
            },
            {
                "titulo": "Explorando el consumo de tabaco",
                "dialogo_paciente": "Bueno, sí fumo, pero solo unos 10 cigarrillos al día. Mi esposo fuma mucho más que yo. Además, he fumado toda la vida y nunca me había pasado nada. ¿Qué tiene de malo?",
                "opciones": [
                    {
                        "texto": "Entiendo que hayas fumado por muchos años. ¿Podrías contarme más sobre cuándo empezaste a fumar y si has notado cambios en tu salud respiratoria últimamente?",
                        "retroalimentacion": "Muy buena elección. Explorar el contexto y los cambios recientes sin juzgar permite una evaluación más completa.",
                        "puntuacion": 3
                    },
                    {
                        "texto": "10 cigarrillos al día es mucho. Deberías dejar de fumar completamente.",
                        "retroalimentacion": "Podrías mejorar. Aunque el mensaje es correcto, el enfoque es muy directo y puede generar resistencia.",
                        "puntuacion": 2
                    },
                    {
                        "texto": "Bueno, si tu esposo fuma más, entonces no está tan mal. ¿Pero has notado algún problema con tu respiración?",
                        "retroalimentacion": "No recomendable. Comparar con otros normaliza el consumo problemático y no aborda el tema de forma constructiva.",
                        "puntuacion": 1
                    }
                ]
            },
            {
                "titulo": "Identificando consecuencias para la salud",
                "dialogo_paciente": "La verdad es que últimamente me siento más cansada, tengo tos por las mañanas y a veces me falta el aire cuando subo escaleras. Mi esposo dice que es por la edad, pero yo creo que puede ser por el estrés del trabajo. ¿Qué opinan?",
                "opciones": [
                    {
                        "texto": "Es importante que hayas notado esos cambios. ¿Te gustaría que exploremos juntos cómo el tabaco podría estar afectando tu salud respiratoria? Podríamos revisar opciones para mejorar tu capacidad pulmonar.",
                        "retroalimentacion": "Excelente elección. Conectas sus síntomas con el consumo de tabaco de forma educativa y ofreces alternativas constructivas.",
                        "puntuacion": 3
                    },
                    {
                        "texto": "Tu esposo tiene razón, es por la edad. Pero el tabaco empeora todo.",
                        "retroalimentacion": "Podrías mejorar. Aunque la información es correcta, ser tan directo puede generar resistencia.",
                        "puntuacion": 2
                    },
                    {
                        "texto": "El estrés del trabajo puede ser muy fuerte. ¿Has pensado en cambiar de trabajo?",
                        "retroalimentacion": "No recomendable. Evitas abordar el tema del tabaco y no aprovechas la oportunidad educativa.",
                        "puntuacion": 1
                    }
                ]
            },
            {
                "titulo": "Evaluación integral del equipo de salud",
                "dialogo_equipo": "Entiendo que el tabaco puede afectar tu salud. Como parte de tu evaluación integral, necesitamos revisar varios aspectos de tu salud. ¿Te parece bien que conversemos sobre tu alimentación, actividad física y también sobre el consumo de tabaco?",
                "opciones": [
                    {
                        "texto": "Perfecto, me parece bien. Quiero que me ayuden a estar más saludable. ¿Qué más necesitan saber?",
                        "retroalimentacion": "Excelente respuesta del paciente. Muestra apertura y disposición para la evaluación integral.",
                        "puntuacion": 3
                    },
                    {
                        "texto": "Bueno, si es necesario. Pero creo que solo necesito algo para la tos.",
                        "retroalimentacion": "Respuesta parcial. El paciente acepta pero aún no reconoce la importancia del enfoque integral.",
                        "puntuacion": 2
                    },
                    {
                        "texto": "No creo que sea necesario tanto. Solo quiero que me den algo para la tos.",
                        "retroalimentacion": "Respuesta limitada. El paciente no reconoce la importancia de la evaluación integral del equipo de salud.",
                        "puntuacion": 1
                    }
                ]
            },
            {
                "titulo": "Promoviendo el cambio",
                "dialogo_paciente": "Mire, yo sé que debería dejar de fumar, pero es muy difícil. He intentado varias veces y siempre recaigo. ¿Qué más puedo hacer?",
                "opciones": [
                    {
                        "texto": "Entiendo que sea difícil cambiar hábitos. Como equipo de salud, podemos ayudarte con diferentes estrategias. ¿Te gustaría que exploremos juntos algunas alternativas? Podríamos empezar con pequeños cambios y buscar apoyo especializado.",
                        "retroalimentacion": "Excelente elección. Reconoces la dificultad del cambio, enfatizas el trabajo en equipo, ofreces alternativas específicas y consideras apoyo especializado.",
                        "puntuacion": 3
                    },
                    {
                        "texto": "Tienes que ser más fuerte y dejar de fumar. Tu salud está en riesgo.",
                        "retroalimentacion": "Podrías mejorar. Aunque la preocupación es válida, el enfoque es muy autoritario y no considera la complejidad del cambio.",
                        "puntuacion": 2
                    },
                    {
                        "texto": "Bueno, podrías probar con cigarrillos electrónicos, que son menos dañinos.",
                        "retroalimentacion": "No recomendable. Sugerir cigarrillos electrónicos no aborda el problema de fondo y puede ser confuso.",
                        "puntuacion": 1
                    }
                ]
            }
        ],
        "resumen": {
            "descripcion": "María González, una profesora de 52 años, presenta un patrón de consumo de tabaco de larga data que está afectando su salud respiratoria. Este caso demuestra la importancia del modelo biopsicosocial y el trabajo interdisciplinario en la cesación tabáquica.",
            "aprendizajes": [
                "Establecer una relación de confianza reconociendo el trabajo del equipo de salud",
                "Explorar el contexto social, laboral y familiar del paciente desde una perspectiva integral",
                "Conectar síntomas respiratorios con hábitos de vida de forma educativa y holística",
                "Ofrecer alternativas constructivas y realistas para la cesación tabáquica",
                "Trabajar de forma colaborativa con otros profesionales de la salud"
            ],
            "sugerencias": [
                "Modelo biopsicosocial: Practicar la evaluación integral considerando factores biológicos, psicológicos y sociales del paciente.",
                "Trabajo interdisciplinario: Desarrollar habilidades para colaborar efectivamente con médicos, enfermeras, nutricionistas, psicólogos y otros profesionales.",
                "Educación en salud: Practicar cómo explicar los efectos del tabaco en la salud respiratoria de forma clara y comprensible.",
                "Cesación tabáquica: Desarrollar estrategias integrales para el abandono del tabaco, incluyendo apoyo psicológico, farmacológico y social.",
                "Comunicación efectiva: Aprender a abordar temas sensibles sin generar resistencia, usando un tono empático y no juzgador.",
                "Intervenciones breves: Practicar cómo realizar consejería breve sobre tabaco en consultas de rutina, coordinando con otros profesionales."
            ]
        }
    },
    
    "caso_3": {
        "id": "caso_3",
        "titulo": "El Joven Diego: Consumo de alcohol y tabaco en adolescentes",
        "categoria": "Mixto",
        "dificultad": "Avanzada",
        "datos_paciente": {
            "nombre": "Diego Ramírez",
            "edad": 17,
            "sexo": "Masculino",
            "contexto": "Diego es un estudiante de enseñanza media que vive con sus padres. Sus amigos consumen alcohol y tabaco en fiestas. Sus padres están preocupados porque ha bajado sus notas y ha cambiado su comportamiento."
        },
        "motivo_consulta": "Diego acude al centro de salud acompañado por sus padres, quienes están preocupados por cambios en su comportamiento y rendimiento escolar. El equipo de salud (médico, enfermera, técnico en enfermería, psicólogo) realiza una evaluación integral. Durante la entrevista, Diego menciona que 'solo toma en fiestas' y que 'todos sus amigos fuman'.",
        "etapas": [
            {
                "titulo": "Estableciendo la relación terapéutica",
                "dialogo_paciente": "No entiendo por qué mis padres me trajeron aquí. Yo estoy bien, solo que a veces tomo un poco en las fiestas con mis amigos. ¿Qué tiene de malo? Todos los jóvenes de mi edad lo hacen.",
                "opciones": [
                    {
                        "texto": "Entiendo que te sientas confundido. Como equipo de salud, queremos ayudarte a estar bien. ¿Podrías contarme más sobre cómo te sientes últimamente y qué cambios has notado en tu vida?",
                        "retroalimentacion": "Excelente elección. Demuestras empatía, reconoces el trabajo en equipo y abres la puerta para una conversación más profunda sin ser invasivo.",
                        "puntuacion": 3
                    },
                    {
                        "texto": "Bueno, si tus padres te trajeron, debe ser por algo. ¿Qué te preocupa?",
                        "retroalimentacion": "Podrías mejorar. Aunque muestras interés, podrías ser más cálido y reconocer el trabajo del equipo de salud.",
                        "puntuacion": 2
                    },
                    {
                        "texto": "Tienes razón, todos los jóvenes toman. No es nada grave.",
                        "retroalimentacion": "No recomendable. Normalizas el consumo problemático y no aprovechas la oportunidad para establecer una relación de confianza.",
                        "puntuacion": 1
                    }
                ]
            },
            {
                "titulo": "Explorando el contexto social y familiar",
                "dialogo_paciente": "Bueno, mis amigos toman y fuman en las fiestas. Yo también, pero no tanto como ellos. Mis padres no entienden que es normal a mi edad. Además, mis notas han bajado un poco, pero es por el estrés de la universidad.",
                "opciones": [
                    {
                        "texto": "Entiendo que te sientas presionado por tus padres y amigos. ¿Podrías contarme más sobre cómo te sientes con estos cambios en tu vida y qué te gustaría lograr?",
                        "retroalimentacion": "Muy buena elección. Reconoces las presiones sociales y familiares sin juzgar, y exploras sus metas personales.",
                        "puntuacion": 3
                    },
                    {
                        "texto": "Tus padres tienen razón en preocuparse. El alcohol y tabaco son malos para tu edad.",
                        "retroalimentacion": "Podrías mejorar. Aunque el mensaje es correcto, el enfoque es muy directo y puede generar resistencia.",
                        "puntuacion": 2
                    },
                    {
                        "texto": "Bueno, si tus amigos lo hacen, entonces no está tan mal. ¿Pero has notado algún problema con tus estudios?",
                        "retroalimentacion": "No recomendable. Normalizas el consumo problemático y no aborda el tema de forma constructiva.",
                        "puntuacion": 1
                    }
                ]
            },
            {
                "titulo": "Identificando consecuencias y motivación",
                "dialogo_paciente": "La verdad es que últimamente me siento más cansado, tengo problemas para concentrarme en clase y mis padres dicen que he cambiado. Yo creo que es por el estrés de la universidad, pero no sé. ¿Qué opinan?",
                "opciones": [
                    {
                        "texto": "Es importante que hayas notado esos cambios. ¿Te gustaría que exploremos juntos cómo el alcohol y tabaco podrían estar afectando tu concentración y energía? Podríamos revisar opciones para mejorar tu rendimiento académico.",
                        "retroalimentacion": "Excelente elección. Conectas sus síntomas con el consumo de forma educativa y ofreces alternativas constructivas.",
                        "puntuacion": 3
                    },
                    {
                        "texto": "Tus padres tienen razón, el alcohol y tabaco afectan tu cerebro. Deberías dejar de consumir.",
                        "retroalimentacion": "Podrías mejorar. Aunque la información es correcta, ser tan directo puede generar resistencia.",
                        "puntuacion": 2
                    },
                    {
                        "texto": "El estrés de la universidad puede ser muy fuerte. ¿Has pensado en cambiar de carrera?",
                        "retroalimentacion": "No recomendable. Evitas abordar el tema del consumo y no aprovechas la oportunidad educativa.",
                        "puntuacion": 1
                    }
                ]
            },
            {
                "titulo": "Evaluación integral del equipo de salud",
                "dialogo_equipo": "Entiendo que el consumo puede afectar tu salud. Como parte de tu evaluación integral, necesitamos revisar varios aspectos de tu salud. ¿Te parece bien que conversemos sobre tu alimentación, actividad física, rendimiento académico y también sobre el consumo de alcohol y tabaco?",
                "opciones": [
                    {
                        "texto": "Perfecto, me parece bien. Quiero que me ayuden a estar más saludable y mejorar en mis estudios. ¿Qué más necesitan saber?",
                        "retroalimentacion": "Excelente respuesta del paciente. Muestra apertura y disposición para la evaluación integral.",
                        "puntuacion": 3
                    },
                    {
                        "texto": "Bueno, si es necesario. Pero creo que solo necesito ayuda con el estrés.",
                        "retroalimentacion": "Respuesta parcial. El paciente acepta pero aún no reconoce la importancia del enfoque integral.",
                        "puntuacion": 2
                    },
                    {
                        "texto": "No creo que sea necesario tanto. Solo quiero que me den algo para el estrés.",
                        "retroalimentacion": "Respuesta limitada. El paciente no reconoce la importancia de la evaluación integral del equipo de salud.",
                        "puntuacion": 1
                    }
                ]
            },
            {
                "titulo": "Promoviendo el cambio",
                "dialogo_paciente": "Mire, yo sé que debería reducir el consumo, pero es muy difícil. Mis amigos siempre me invitan y no quiero quedarme fuera. ¿Qué más puedo hacer?",
                "opciones": [
                    {
                        "texto": "Entiendo que sea difícil cambiar hábitos, especialmente con la presión de los amigos. Como equipo de salud, podemos ayudarte con diferentes estrategias. ¿Te gustaría que exploremos juntos algunas alternativas? Podríamos buscar formas de socializar sin consumir y mejorar tu rendimiento académico.",
                        "retroalimentacion": "Excelente elección. Reconoces la dificultad del cambio, enfatizas el trabajo en equipo, consideras las presiones sociales y ofreces alternativas específicas.",
                        "puntuacion": 3
                    },
                    {
                        "texto": "Tienes que ser más fuerte y dejar de consumir. Tu futuro está en riesgo.",
                        "retroalimentacion": "Podrías mejorar. Aunque la preocupación es válida, el enfoque es muy autoritario y no considera la complejidad del cambio.",
                        "puntuacion": 2
                    },
                    {
                        "texto": "Bueno, podrías probar con cerveza sin alcohol, que es menos dañina.",
                        "retroalimentacion": "No recomendable. Sugerir alternativas de alcohol no aborda el problema de fondo y puede ser confuso.",
                        "puntuacion": 1
                    }
                ]
            }
        ],
        "resumen": {
            "descripcion": "Diego Ramírez, un estudiante de 17 años, presenta un patrón de consumo de alcohol y tabaco en contexto social que está afectando su rendimiento académico y relaciones familiares. Este caso demuestra la importancia del modelo biopsicosocial y el trabajo interdisciplinario en la prevención y tratamiento del consumo problemático en adolescentes.",
            "aprendizajes": [
                "Establecer una relación de confianza reconociendo el trabajo del equipo de salud",
                "Explorar el contexto social, familiar y académico del paciente desde una perspectiva integral",
                "Conectar síntomas con hábitos de vida de forma educativa y holística",
                "Ofrecer alternativas constructivas y realistas considerando las presiones sociales",
                "Trabajar de forma colaborativa con otros profesionales de la salud"
            ],
            "sugerencias": [
                "Modelo biopsicosocial: Practicar la evaluación integral considerando factores biológicos, psicológicos y sociales del paciente adolescente.",
                "Trabajo interdisciplinario: Desarrollar habilidades para colaborar efectivamente con médicos, enfermeras, psicólogos, trabajadores sociales y otros profesionales.",
                "Prevención en adolescentes: Practicar cómo abordar el consumo problemático en jóvenes de forma empática y no juzgadora.",
                "Intervención familiar: Desarrollar estrategias para involucrar a la familia en el proceso de cambio de manera constructiva.",
                "Comunicación efectiva: Aprender a abordar temas sensibles con adolescentes sin generar resistencia.",
                "Intervenciones breves: Practicar cómo realizar consejería breve sobre consumo problemático en consultas de rutina."
            ]
        }
    }
}

def obtener_casos_disponibles():
    """Retorna la lista de casos disponibles"""
    return CASOS_CLINICOS

def obtener_caso(caso_id):
    """Retorna un caso específico por ID"""
    return CASOS_CLINICOS.get(caso_id)

def obtener_casos_por_categoria(categoria):
    """Retorna casos filtrados por categoría"""
    return {k: v for k, v in CASOS_CLINICOS.items() if v['categoria'] == categoria}

def obtener_casos_por_dificultad(dificultad):
    """Retorna casos filtrados por dificultad"""
    return {k: v for k, v in CASOS_CLINICOS.items() if v['dificultad'] == dificultad} 