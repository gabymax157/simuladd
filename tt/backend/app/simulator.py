import numpy as np
import random

def generate_person(id_, target):
    edad = random.choice(target.get('edades', [25,35,45]))
    genero = target.get('genero') or random.choice(['M','F','X'])
    socio = target.get('socioeconomico') or random.choice(['A','B','C'])
    personalidad = {
        'extraversion': np.clip(np.random.normal(0.5,0.15),0,1),
        'agreeableness': np.clip(np.random.normal(0.5,0.15),0,1),
        'conscientiousness': np.clip(np.random.normal(0.5,0.15),0,1),
        'neuroticism': np.clip(np.random.normal(0.5,0.15),0,1),
        'openness': np.clip(np.random.normal(0.5,0.15),0,1),
    }
    media_consumo = random.choice(['tv','instagram','youtube','radio','podcast'])
    return {
        'id': id_,
        'edad': edad,
        'genero': genero,
        'socio': socio,
        'personalidad': personalidad,
        'media_consumo': media_consumo
    }

def analyze_text(copy_text):
    txt = copy_text.lower()
    length = len(txt.split())
    emociones = 0.5
    urgencia = 1.0 if any(w in txt for w in ['ahora','hoy','solo','urgente','oferta']) else 0.0
    beneficio_claro = 1.0 if any(w in txt for w in ['gratis','descuento','%','ahorro','oferta']) else 0.5
    tono = 'informal' if any(w in txt for w in ['vos','che','amigo']) else 'neutro'
    return {
        'length_words': length,
        'emociones': emociones,
        'urgencia': urgencia,
        'beneficio_claro': beneficio_claro,
        'tono': tono
    }

def person_response(person, text_features):
    base = 0.05
    openness = person['personalidad']['openness']
    extrav = person['personalidad']['extraversion']
    atractivo = 0.2 + 0.5 * text_features['beneficio_claro'] + 0.2 * text_features['emociones']
    media_bonus = 0.1 if person['media_consumo'] in ['instagram','youtube'] and text_features.get('format','')=='video' else 0.0
    prob_compra = np.clip(base + 0.45*atractivo + 0.2*openness + 0.1*extrav + media_bonus, 0,1)
    recuerdo = np.clip(0.25 + 0.45*text_features['beneficio_claro'] + 0.2*openness, 0,1)
    reasons = []
    if text_features['beneficio_claro'] < 0.75:
        reasons.append('No queda claro el beneficio')
    if text_features['urgencia']>0:
        reasons.append('La oferta comunica urgencia')
    if person['personalidad']['openness']>0.7:
        reasons.append('Le atraen propuestas novedosas')
    return {
        'prob_compra': float(prob_compra),
        'recuerdo': float(recuerdo),
        'reasons': reasons
    }

def run_simulation(input_dict):
    ad = input_dict
    n = max(100, min(ad.get('n_simulaciones', 1000), 5000))
    target = ad.get('target', {})
    text_features = analyze_text(ad.get('copy',''))
    persons = [generate_person(i, target) for i in range(n)]
    results = [person_response(p, text_features) for p in persons]
    probs = [r['prob_compra'] for r in results]
    recuerdos = [r['recuerdo'] for r in results]
    avg_prob = float(np.mean(probs))
    avg_recuerdo = float(np.mean(recuerdos))
    promotores = sum(1 for p in probs if p>=0.75)
    detractores = sum(1 for p in probs if p<=0.25)
    nps = (promotores - detractores)/n * 100
    razones = {}
    for r in results:
        for reason in r['reasons']:
            razones[reason] = razones.get(reason,0)+1
    razones_sorted = sorted(razones.items(), key=lambda x:-x[1])
    top_reasons = [r[0] for r in razones_sorted[:5]]
    recomendaciones = []
    if text_features['beneficio_claro']<0.75:
        recomendaciones.append('Hacer más explícito el beneficio/valor de la oferta')
    if avg_recuerdo<0.4:
        recomendaciones.append('Mejorar elementos memorables (slogan, visuales, ancla emocional)')
    if nps<0:
        recomendaciones.append('Revisar tono u oferta; puede generar rechazo en segmentos')
    return {
        'resumen_ejecutivo': {
            'prob_compra_media': round(avg_prob,3),
            'recuerdo_medio': round(avg_recuerdo,3),
            'nps_estimado': round(nps,1),
            'top_reasons': top_reasons
        },
        'distribucion': {
            'probs': probs[:200],
            'recuerdos': recuerdos[:200]
        },
        'recomendaciones': recomendaciones,
        'params': {
            'n_simulaciones': n,
            'text_features': text_features
        }
    }
