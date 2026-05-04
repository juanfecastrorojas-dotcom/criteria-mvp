from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "CRITERIA_secret_key"


# ======================================================
# PREGUNTAS DEL MVP
# ======================================================

questions = [
    {
        "id": 1,
        "category": "Seguridad y justicia",
        "title": "Protesta social y orden público",
        "text": "Una protesta legítima termina bloqueando una vía principal durante dos días. Hay pérdidas económicas, pero también reclamos sociales no atendidos. ¿Qué decisión tomarías primero?",
        "context": "El dilema no es estar a favor o en contra de la protesta, sino decidir cómo equilibrar derechos ciudadanos, movilidad, economía y autoridad estatal.",
        "source": "Caso simulado basado en tensiones reales entre protesta social, movilidad y orden público.",
        "options": {
            "A": {"text": "Abrir una mesa inmediata con voceros y levantar el bloqueo mediante acuerdo verificable.", "meaning": "Prioriza salida institucional negociada."},
            "B": {"text": "Restablecer la movilidad con intervención gradual y luego abrir negociación.", "meaning": "Prioriza orden público con canal posterior de diálogo."},
            "C": {"text": "Designar mediadores externos, documentar abusos y condicionar cualquier intervención al respeto de protocolos.", "meaning": "Prioriza garantías, control y legitimidad del proceso."}
        }
    },
    {
        "id": 2,
        "category": "Seguridad y justicia",
        "title": "Grupo armado en zona rural",
        "text": "En una región apartada, un grupo armado controla rutas ilegales, pero también impone normas donde el Estado casi no llega. La comunidad pide seguridad, vías y oportunidades. ¿Qué harías primero?",
        "context": "El reto real es que una respuesta puramente militar puede ser insuficiente, pero una negociación sin presencia estatal puede fracasar.",
        "source": "Caso simulado basado en conflictos territoriales y ausencia estatal.",
        "options": {
            "A": {"text": "Entrar con fuerza pública, control territorial y judicialización rápida de cabecillas.", "meaning": "Prioriza recuperación inmediata de autoridad."},
            "B": {"text": "Implementar un plan integral: seguridad, inversión social, vías y sustitución de economías ilegales.", "meaning": "Prioriza solución territorial combinada."},
            "C": {"text": "Abrir negociación condicionada a cese de violencia y verificación independiente.", "meaning": "Prioriza reducción del conflicto mediante acuerdos."}
        }
    },
    {
        "id": 3,
        "category": "Economía y empleo",
        "title": "Salario mínimo y pequeñas empresas",
        "text": "El costo de vida sube y los trabajadores piden un aumento fuerte del salario mínimo. Pequeñas empresas advierten que podrían despedir personal. ¿Qué decisión tomarías?",
        "context": "Aquí no hay respuesta gratis: subir salarios mejora ingresos, pero puede presionar costos laborales si no se acompaña de otras medidas.",
        "source": "Caso simulado basado en discusiones de salario mínimo, inflación y empleo formal.",
        "options": {
            "A": {"text": "Aumento alto con alivios temporales para micro y pequeñas empresas que mantengan empleo.", "meaning": "Busca proteger ingreso y empleo al mismo tiempo."},
            "B": {"text": "Aumento moderado ligado a inflación y productividad para evitar destrucción de empleo.", "meaning": "Busca estabilidad laboral y empresarial."},
            "C": {"text": "Aumento alto financiado por mayor carga a sectores con mayores utilidades.", "meaning": "Busca redistribución directa hacia trabajadores."}
        }
    },
    {
        "id": 4,
        "category": "Economía y empleo",
        "title": "Empresa contaminante que genera empleo",
        "text": "Una empresa importante genera miles de empleos, pero incumple normas ambientales. Cerrarla afectaría la economía local; permitirle seguir afecta salud y ecosistemas. ¿Qué harías?",
        "context": "La decisión obliga a balancear empleo, legalidad, medio ambiente y transición productiva.",
        "source": "Caso simulado basado en conflictos entre empleo, producción y regulación ambiental.",
        "options": {
            "A": {"text": "Sancionar, exigir plan de reconversión y permitir operación condicionada bajo vigilancia estricta.", "meaning": "Prioriza transición regulada."},
            "B": {"text": "Suspender operaciones hasta que cumpla las normas ambientales.", "meaning": "Prioriza protección ambiental y cumplimiento legal."},
            "C": {"text": "Dar plazo amplio de adaptación para evitar pérdida masiva de empleo.", "meaning": "Prioriza estabilidad económica local."}
        }
    },
    {
        "id": 5,
        "category": "Salud",
        "title": "Crisis hospitalaria regional",
        "text": "Un hospital público está colapsado. Las clínicas privadas cercanas tienen capacidad, pero cobran más. Hay pacientes esperando atención urgente. ¿Qué decisión tomarías?",
        "context": "El dilema es si resolver la urgencia con privados, fortalecer lo público o reorganizar el sistema para evitar nuevos colapsos.",
        "source": "Caso simulado basado en acceso, capacidad hospitalaria y modelo mixto de salud.",
        "options": {
            "A": {"text": "Contratar temporalmente servicios privados mientras se fortalece el hospital público.", "meaning": "Prioriza atención inmediata con transición."},
            "B": {"text": "Invertir directamente en el hospital público, aunque la solución tarde más.", "meaning": "Prioriza capacidad estatal permanente."},
            "C": {"text": "Crear una red regulada de atención entre hospital público y privados con tarifas controladas.", "meaning": "Prioriza coordinación y regulación del sistema."}
        }
    },
    {
        "id": 6,
        "category": "Salud",
        "title": "EPS con fallas, pero con cobertura",
        "text": "Una EPS acumula quejas por demoras, pero cubre miles de pacientes en zonas donde el Estado aún no tiene capacidad directa. ¿Qué harías?",
        "context": "Eliminar un actor puede corregir abusos, pero también puede generar vacío operativo si no existe reemplazo real.",
        "source": "Caso simulado basado en debates sobre EPS, aseguramiento y continuidad del servicio.",
        "options": {
            "A": {"text": "Intervenirla y reemplazarla gradualmente según indicadores de desempeño.", "meaning": "Prioriza transición controlada."},
            "B": {"text": "Eliminar su función y trasladar la gestión al Estado.", "meaning": "Prioriza cambio estructural."},
            "C": {"text": "Mantenerla bajo vigilancia estricta, multas y obligación de mejorar tiempos de atención.", "meaning": "Prioriza continuidad con control."}
        }
    },
    {
        "id": 7,
        "category": "Educación",
        "title": "Universidad gratuita o educación técnica",
        "text": "El presupuesto educativo alcanza para ampliar cupos gratuitos universitarios o para crear formación técnica masiva conectada con empleo regional. No alcanza para ambas al mismo nivel. ¿Qué priorizarías?",
        "context": "La pregunta no es si la educación importa, sino qué tipo de inversión genera mayor impacto social y laboral en el corto y mediano plazo.",
        "source": "Caso simulado basado en educación superior, empleabilidad y cobertura.",
        "options": {
            "A": {"text": "Financiar rutas combinadas: técnica, tecnológica y universitaria con posibilidad de avanzar por etapas.", "meaning": "Prioriza flexibilidad educativa."},
            "B": {"text": "Ampliar gratuidad universitaria para reducir barreras de acceso.", "meaning": "Prioriza acceso a educación profesional."},
            "C": {"text": "Priorizar formación técnica conectada con empresas y sectores productivos regionales.", "meaning": "Prioriza empleabilidad rápida."}
        }
    },
    {
        "id": 8,
        "category": "Medio ambiente y energía",
        "title": "Petróleo y transición energética",
        "text": "El país depende de ingresos petroleros para financiar gasto social, pero también necesita reducir emisiones y preparar nuevas fuentes de energía. ¿Qué camino tomarías?",
        "context": "Una transición demasiado lenta profundiza dependencia; una demasiado rápida puede afectar ingresos públicos.",
        "source": "Caso simulado basado en transición energética y sostenibilidad fiscal.",
        "options": {
            "A": {"text": "Reducir gradualmente la dependencia petrolera mientras se financian energías limpias con ingresos actuales.", "meaning": "Prioriza transición progresiva."},
            "B": {"text": "Detener nueva exploración y acelerar inversión en renovables.", "meaning": "Prioriza ruptura rápida con el modelo fósil."},
            "C": {"text": "Mantener exploración mientras no exista reemplazo fiscal y energético suficiente.", "meaning": "Prioriza estabilidad económica."}
        }
    },
    {
        "id": 9,
        "category": "Política y gobernanza",
        "title": "Congreso costoso y baja confianza",
        "text": "La ciudadanía percibe que el Congreso es costoso y poco confiable. Reducir curules puede ahorrar recursos, pero también disminuir representación regional. ¿Qué harías?",
        "context": "El problema no es solo el tamaño del Congreso, sino la calidad de la representación, los privilegios y la rendición de cuentas.",
        "source": "Caso simulado basado en reforma política y confianza institucional.",
        "options": {
            "A": {"text": "Reducir privilegios, endurecer rendición de cuentas y mantener representación territorial.", "meaning": "Prioriza legitimidad institucional sin reducir representación."},
            "B": {"text": "Reducir el número de congresistas y simplificar la estructura legislativa.", "meaning": "Prioriza austeridad y eficiencia."},
            "C": {"text": "Someter reformas clave a consulta ciudadana con información técnica previa.", "meaning": "Prioriza participación informada."}
        }
    },
    {
        "id": 10,
        "category": "Temas sociales",
        "title": "Derechos, cultura y política pública",
        "text": "Una política pública busca ampliar derechos de grupos históricamente discriminados, pero una parte de la población siente que afecta sus valores culturales o familiares. ¿Qué harías?",
        "context": "El dilema está entre igualdad ante la ley, libertad cultural, pedagogía pública y límites del Estado.",
        "source": "Caso simulado basado en derechos civiles, valores sociales y políticas de inclusión.",
        "options": {
            "A": {"text": "Garantizar derechos con pedagogía pública y evaluación de impacto.", "meaning": "Prioriza derechos con implementación gradual y medible."},
            "B": {"text": "Ampliar derechos de forma directa aunque exista resistencia cultural.", "meaning": "Prioriza igualdad jurídica inmediata."},
            "C": {"text": "Limitar cambios y proteger la autonomía de comunidades e instituciones tradicionales.", "meaning": "Prioriza continuidad cultural y valores tradicionales."}
        }
    }
]


# ======================================================
# PERFILES POLÍTICOS SIMULADOS
# ======================================================

candidates = {
    "alejandro-rivas": {
        "name": "Alejandro Rivas",
        "label": "Centro derecha",
        "photo": "candidato_alejandro.png",
        "description": "Exgobernador regional con énfasis en infraestructura, seguridad territorial y atracción de inversión privada.",
        "short_profile": "Perfil de gestión ejecutiva, fuerte en obras públicas, pero con alertas por seguridad y transparencia.",
        "bot_comment": "Alejandro destaca por su enfoque ejecutivo en infraestructura, inversión y gestión territorial. Su mayor fortaleza es convertir prioridades económicas en proyectos visibles.",
        "answers": {
            1: "B", 2: "B", 3: "B", 4: "C", 5: "A",
            6: "C", 7: "C", 8: "C", 9: "B", 10: "C"
        },
        "achievements": [
            "Impulsó un plan regional de infraestructura vial durante su periodo como gobernador simulado.",
            "Aumentó la inversión privada en proyectos de transporte y logística.",
            "Fortaleció programas de seguridad urbana con tecnología de vigilancia."
        ],
        "risks": [
            "Durante su administración simulada aumentó el índice de criminalidad en zonas rurales.",
            "Fue cuestionado por falta de respuesta frente a denuncias de contratación pública.",
            "Su discurso de eficiencia no siempre coincide con indicadores sociales."
        ],
        "coherence": [
            "Prometió priorizar infraestructura y efectivamente ejecutó obras viales.",
            "Prometió seguridad, pero los indicadores de criminalidad no mejoraron de forma consistente.",
            "Defiende transparencia, pero ignoró alertas tempranas de posibles irregularidades contractuales."
        ],
        "sources": [
            "Informe simulado de ejecución presupuestal regional 2022.",
            "Registro simulado de indicadores de seguridad territorial 2021-2023.",
            "Programa de gobierno simulado: Infraestructura y Competitividad."
        ]
    },

    "valeria-mendoza": {
        "name": "Valeria Mendoza",
        "label": "Centro izquierda",
        "photo": "candidato_valeria.png",
        "description": "Exsecretaria de desarrollo social enfocada en educación, salud preventiva y reducción de desigualdad.",
        "short_profile": "Perfil social con énfasis en inclusión y gasto público focalizado.",
        "bot_comment": "Valeria destaca por conectar política social con necesidades concretas de la población. Su mayor fortaleza es poner educación, salud y equidad en el centro de la decisión pública.",
        "answers": {
            1: "A", 2: "B", 3: "A", 4: "A", 5: "C",
            6: "A", 7: "A", 8: "A", 9: "A", 10: "A"
        },
        "achievements": [
            "Amplió programas simulados de permanencia escolar.",
            "Fortaleció campañas de prevención en salud pública.",
            "Promovió subsidios condicionados para población vulnerable."
        ],
        "risks": [
            "Sus propuestas requieren alta capacidad fiscal.",
            "Algunos programas tuvieron baja medición de impacto.",
            "Puede subestimar restricciones presupuestales."
        ],
        "coherence": [
            "Su discurso social coincide con sus decisiones en educación y salud.",
            "Promueve prevención, pero no siempre define fuentes claras de financiación.",
            "Defiende inclusión y mantiene coherencia en políticas de género."
        ],
        "sources": [
            "Plan social simulado 2020-2023.",
            "Informe simulado de cobertura educativa regional.",
            "Documento programático simulado: Equidad y Derechos."
        ]
    },

    "martin-castillo": {
        "name": "Martín Castillo",
        "label": "Centro pragmático",
        "photo": "candidato_martin.png",
        "description": "Consultor público y exdirector de planeación con enfoque técnico, gradual y fiscalmente moderado.",
        "short_profile": "Perfil técnico que evita extremos y prioriza evidencia, transición gradual e indicadores.",
        "bot_comment": "Martín destaca por su criterio técnico y su tendencia a evitar decisiones improvisadas. Su mayor fortaleza es buscar equilibrio entre impacto, evidencia y sostenibilidad fiscal.",
        "answers": {
            1: "C", 2: "B", 3: "A", 4: "A", 5: "C",
            6: "A", 7: "A", 8: "A", 9: "C", 10: "A"
        },
        "achievements": [
            "Diseñó tableros simulados de seguimiento a política pública.",
            "Promovió decisiones presupuestales basadas en indicadores.",
            "Estructuró pilotos de evaluación de impacto en programas sociales."
        ],
        "risks": [
            "Puede parecer ambiguo en temas de alta polarización.",
            "Su enfoque gradual puede ser lento frente a crisis urgentes.",
            "Depende mucho de capacidad técnica institucional."
        ],
        "coherence": [
            "Su discurso técnico coincide con decisiones de transición gradual.",
            "Evita promesas maximalistas y prioriza sostenibilidad fiscal.",
            "Mantiene coherencia en temas de regulación y evaluación."
        ],
        "sources": [
            "Informe simulado de planeación pública 2023.",
            "Matriz simulada de evaluación de impacto.",
            "Documento programático simulado: Gobierno basado en evidencia."
        ]
    },

    "camila-ortega": {
        "name": "Camila Ortega",
        "label": "Progresista",
        "photo": "candidato_camila.png",
        "description": "Lideresa política con énfasis en derechos sociales, transición energética, género y participación ciudadana.",
        "short_profile": "Perfil progresista fuerte en derechos, ambiente y participación, con dudas sobre viabilidad fiscal.",
        "bot_comment": "Camila destaca por su defensa consistente de derechos, participación ciudadana y transición ambiental. Su mayor fortaleza es empujar cambios estructurales que otros candidatos suelen evitar.",
        "answers": {
            1: "A", 2: "C", 3: "C", 4: "B", 5: "B",
            6: "B", 7: "B", 8: "B", 9: "C", 10: "B"
        },
        "achievements": [
            "Impulsó consultas ciudadanas simuladas sobre ambiente.",
            "Promovió políticas de género y diversidad.",
            "Defendió transición energética acelerada."
        ],
        "risks": [
            "Algunas propuestas tienen alta presión presupuestal.",
            "Puede generar resistencia en sectores productivos tradicionales.",
            "Su agenda depende de amplios acuerdos políticos."
        ],
        "coherence": [
            "Su discurso ambiental coincide con su postura contra nueva exploración petrolera.",
            "Defiende derechos sociales de forma consistente.",
            "La mayor tensión está entre ambición programática y viabilidad presupuestal."
        ],
        "sources": [
            "Programa simulado de transición energética.",
            "Registro simulado de debates de política social.",
            "Documento programático simulado: Derechos y Democracia."
        ]
    },

    "ricardo-salazar": {
        "name": "Ricardo Salazar",
        "label": "Derecha / Orden institucional",
        "photo": "candidato_ricardo.png",
        "description": "Exsenador simulado con énfasis en seguridad, autoridad institucional, estabilidad económica y valores tradicionales.",
        "short_profile": "Perfil fuerte en orden y mercado, pero con baja apertura en derechos sociales y cambios institucionales.",
        "bot_comment": "Ricardo destaca por su claridad en seguridad, autoridad institucional y estabilidad económica. Su mayor fortaleza es ofrecer una línea de decisión firme en escenarios de incertidumbre.",
        "answers": {
            1: "B", 2: "A", 3: "B", 4: "C", 5: "A",
            6: "C", 7: "C", 8: "C", 9: "B", 10: "C"
        },
        "achievements": [
            "Promovió iniciativas simuladas de fortalecimiento policial.",
            "Defendió incentivos tributarios para inversión privada.",
            "Apoyó reformas orientadas a estabilidad empresarial."
        ],
        "risks": [
            "Puede subestimar desigualdad territorial y barreras sociales.",
            "Tiene baja afinidad con agendas de género y transición ambiental acelerada.",
            "Su enfoque punitivo puede no resolver causas estructurales."
        ],
        "coherence": [
            "Su discurso de seguridad coincide con sus decisiones de orden público.",
            "Defiende empresa privada de forma consistente.",
            "Presenta tensión entre eficiencia económica y protección social."
        ],
        "sources": [
            "Registro legislativo simulado 2019-2023.",
            "Programa económico simulado: Orden y Crecimiento.",
            "Informe simulado de seguridad y justicia."
        ]
    }
}

# ======================================================
# VOTOBOT: IA BÁSICA SIMULADA
# ======================================================

def bot_intro(voter_status):
    if voter_status == "si":
        return "Perfecto. No voy a intentar cambiar tu voto. Voy a contrastarlo con decisiones públicas concretas."
    elif voter_status == "no":
        return "Bien. Entonces no vamos a hablar de candidatos todavía. Primero vamos a descubrir qué decisiones priorizas."
    elif voter_status == "indeciso":
        return "Eso es normal. La idea es ayudarte a ordenar tus prioridades sin depender solo de propaganda."
    return "Te voy a mostrar situaciones reales de decisión pública. Responde lo que tú harías."


def bot_message_by_question(index):
    messages = [
        "Primera decisión. No respondas por ideología, responde por prioridad.",
        "Ahora piensa en seguridad: ¿prefieres negociar, confrontar o combinar estrategias?",
        "Pasemos a economía. Aquí no hay respuesta gratis: toda decisión tiene costos.",
        "Ahora impuestos. La pregunta real es quién debe financiar más al Estado.",
        "Entramos en salud. Decide pensando en acceso, eficiencia y sostenibilidad.",
        "Este tema es delicado: las EPS. Evita responder por rabia; responde por modelo.",
        "Educación. Piensa en acceso, justicia y financiación.",
        "Ambiente y energía. Aquí el conflicto es entre ingresos actuales y futuro sostenible.",
        "Democracia. Participar más no siempre significa participar mejor.",
        "Última decisión. Piensa en derechos, cultura y evidencia."
    ]

    if index < len(messages):
        return messages[index]

    return "Siguiente decisión. Mantén el criterio: decide como si tuvieras responsabilidad pública."


def basic_ai_analysis(user_answers):
    counts = {"A": 0, "B": 0, "C": 0}

    for answer in user_answers.values():
        if answer in counts:
            counts[answer] += 1

    dominant = max(counts, key=counts.get)

    if dominant == "A":
        tendency = "Tu patrón muestra inclinación hacia políticas sociales, intervención estatal, derechos ciudadanos y prevención."
        risk = "Punto ciego posible: podrías subestimar costos fiscales, capacidad institucional o impactos económicos."
    elif dominant == "B":
        tendency = "Tu patrón muestra inclinación hacia seguridad, estabilidad económica, empresa privada y valores tradicionales."
        risk = "Punto ciego posible: podrías subestimar desigualdades sociales, barreras de acceso o efectos de políticas rígidas."
    else:
        tendency = "Tu patrón muestra inclinación hacia soluciones técnicas, graduales, equilibradas y basadas en evidencia."
        risk = "Punto ciego posible: podrías caer en soluciones demasiado moderadas frente a problemas urgentes."

    return {
        "counts": counts,
        "dominant": dominant,
        "tendency": tendency,
        "risk": risk
    }


# ======================================================
# LÓGICA DE RESULTADOS
# ======================================================

def calculate_affinity(user_answers, candidate_answers):
    total_score = 0
    max_score = 0
    matched_details = []
    different_details = []

    similarity_matrix = {
        "A": {"A": 1.0, "B": 0.2, "C": 0.6},
        "B": {"A": 0.2, "B": 1.0, "C": 0.6},
        "C": {"A": 0.6, "B": 0.6, "C": 1.0}
    }

    category_weights = {
        "Seguridad y justicia": 1.2,
        "Economía y empleo": 1.2,
        "Salud": 1.1,
        "Educación": 1.1,
        "Medio ambiente y energía": 1.0,
        "Política y gobernanza": 1.0,
        "Temas sociales": 1.0
    }

    for question in questions:
        question_id = question["id"]
        user_option = user_answers.get(str(question_id))
        candidate_option = candidate_answers.get(question_id)

        if user_option is None or candidate_option is None:
            continue

        weight = category_weights.get(question["category"], 1.0)
        score = similarity_matrix[user_option][candidate_option] * weight

        total_score += score
        max_score += 1.0 * weight

        user_option_text = question["options"][user_option]["text"]
        candidate_option_text = question["options"][candidate_option]["text"]

        detail = {
            "category": question["category"],
            "question_title": question["title"],
            "question_text": question["text"],
            "user_answer": user_option_text,
            "profile_answer": candidate_option_text,
            "source": question["source"],
            "partial_score": round(score, 2)
        }

        if user_option == candidate_option:
            matched_details.append(detail)
        else:
            different_details.append(detail)

    affinity = round((total_score / max_score) * 100, 2)

    return {
        "affinity": affinity,
        "matches": len(matched_details),
        "total": len(questions),
        "matched_details": matched_details,
        "different_details": different_details
    }


def interpret_result(affinity):
    if affinity >= 80:
        return "Alta afinidad: tus decisiones coinciden fuertemente con este perfil."
    elif affinity >= 50:
        return "Afinidad media: compartes varias prioridades, pero existen diferencias relevantes."
    return "Baja afinidad: tus decisiones se alejan de las prioridades de este perfil."


def build_contrast_message(initial_preference, top_result):
    if initial_preference == "No estoy seguro":
        return "Entraste sin una preferencia clara. El resultado muestra qué candidato se acerca más a tus decisiones concretas."

    if initial_preference == top_result:
        return "Tu percepción inicial coincide con tus decisiones. Hay coherencia entre lo que creías y lo que respondiste."
    else:
        return "Tu percepción inicial no coincide completamente con tus decisiones. Esto puede indicar que tu afinidad real es distinta a la que imaginabas."
def apply_tiebreaker_adjustment(results, priority):
    """
    Ajusta el ranking cuando los dos primeros candidatos quedan muy cerca.
    """

    priority_bonus = {
        "social": ["Camila Ortega", "Valeria Mendoza"],
        "security": ["Ricardo Salazar", "Alejandro Rivas"],
        "technical": ["Martín Castillo"]
    }

    for result in results:
        if result["name"] in priority_bonus.get(priority, []):
            result["affinity"] = min(result["affinity"] + 5, 100)
            result["interpretation"] = result["interpretation"] + " Ajustado por prioridad final del usuario."

    results = sorted(
        results,
        key=lambda result: result["affinity"],
        reverse=True
    )

    return results
# ======================================================
# RUTAS
# ======================================================

@app.route("/")
def index():
    session.clear()
    return render_template("index.html")


@app.route("/start", methods=["POST"])
def start():
    voter_status = request.form.get("voter_status")

    if voter_status == "si":
        initial_preference = request.form.get("initial_preference")
        initial_reason = request.form.get("initial_reason")

        if not initial_preference or not initial_reason:
            return redirect(url_for("index"))
    else:
        initial_preference = "No estoy seguro"
        initial_reason = "El usuario inició sin una preferencia definida."

    session["voter_status"] = voter_status
    session["initial_preference"] = initial_preference
    session["initial_reason"] = initial_reason
    session["answers"] = {}
    session["current_question"] = 0
    session["tiebreaker_done"] = False
    session.pop("pending_results", None)
    session.pop("adjusted_results", None)

    return redirect(url_for("question_card"))

@app.route("/question")
def question_card():
    if "answers" not in session or "current_question" not in session:
        session.clear()
        return redirect(url_for("index"))

    current_question = session.get("current_question", 0)

    if current_question >= len(questions):
        return redirect(url_for("loading"))

    question = questions[current_question]
    progress = round(((current_question + 1) / len(questions)) * 100)

    return render_template(
        "question_card.html",
        question=question,
        question_number=current_question + 1,
        total_questions=len(questions),
        progress=progress,
        bot_message=bot_message_by_question(current_question)
    )


@app.route("/answer", methods=["POST"])
def answer():
    selected_answer = request.form.get("answer")
    current_question = session.get("current_question", 0)

    if selected_answer is None:
        return redirect(url_for("question_card"))

    question = questions[current_question]

    answers = session.get("answers", {})
    answers[str(question["id"])] = selected_answer

    session["answers"] = answers
    session["current_question"] = current_question + 1

    return redirect(url_for("question_card"))


@app.route("/loading")
def loading():
    user_answers = session.get("answers", {})

    if len(user_answers) < len(questions):
        session.clear()
        return redirect(url_for("index"))

    return render_template("loading.html")


@app.route("/tiebreaker")
def tiebreaker():
    if not session.get("tiebreaker_needed"):
        return redirect(url_for("results"))

    # recalcula resultados (NO usar session)
    user_answers = session.get("answers", {})
    results = []

    for slug, data in candidates.items():
        calc = calculate_affinity(user_answers, data["answers"])

        results.append({
            "name": data["name"],
            "affinity": calc["affinity"]
        })

    results = sorted(results, key=lambda x: x["affinity"], reverse=True)

    return render_template(
        "tiebreaker.html",
        top_candidate=results[0],
        second_candidate=results[1]
    )


@app.route("/resolve_tiebreaker", methods=["POST"])
def resolve_tiebreaker():
    priority = request.form.get("priority")

    session["tiebreaker_done"] = True
    session["priority"] = priority

    return redirect(url_for("results"))

@app.route("/results")
def results():
    user_answers = session.get("answers", {})

    if len(user_answers) < len(questions):
        session.clear()
        return redirect(url_for("index"))

    adjusted_results = session.get("adjusted_results")

    ai_analysis = basic_ai_analysis(user_answers)
    final_results = []

    for candidate_slug, candidate_data in candidates.items():
        calculation = calculate_affinity(user_answers, candidate_data["answers"])

        final_results.append({
            "slug": candidate_slug,
            "name": candidate_data["name"],
            "label": candidate_data["label"],
            "photo": candidate_data["photo"],
            "description": candidate_data["description"],
            "affinity": calculation["affinity"],
            "interpretation": interpret_result(calculation["affinity"]),
            "matches": calculation["matches"],
            "total": calculation["total"],
            "matched_details": calculation["matched_details"],
            "different_details": calculation["different_details"]
        })

    final_results = sorted(
        final_results,
        key=lambda result: result["affinity"],
        reverse=True
    )
    priority = session.get("priority")

    if priority:
     final_results = apply_tiebreaker_adjustment(final_results, priority)

    if adjusted_results:
        final_results = adjusted_results
    else:
        difference = final_results[0]["affinity"] - final_results[1]["affinity"]
        tiebreaker_done = session.get("tiebreaker_done", False)

        if difference <= 10 and not tiebreaker_done:
         session["tiebreaker_needed"] = True
         return redirect(url_for("tiebreaker"))

    voter_status = session.get("voter_status", "indeciso")
    initial_preference = session.get("initial_preference", "No registrado")
    initial_reason = session.get("initial_reason", "No registrado")
    top_result = final_results[0]["name"]

    contrast_message = build_contrast_message(initial_preference, top_result)

    return render_template(
        "results.html",
        results=final_results,
        ai_analysis=ai_analysis,
        voter_status=voter_status,
        initial_preference=initial_preference,
        initial_reason=initial_reason,
        top_result=top_result,
        contrast_message=contrast_message
    )

@app.route("/candidate/<slug>")
def candidate_profile(slug):
    candidate = candidates.get(slug)

    if candidate is None:
        return redirect(url_for("results"))

    return render_template(
    "candidate_profile.html",
    candidate=candidate,
    bot_message=candidate.get("bot_comment", "Este candidato tiene elementos relevantes para analizar con criterio.")
)
@app.route("/reset")
def reset():
    session.clear()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)