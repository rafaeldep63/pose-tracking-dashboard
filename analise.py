import math


def angulo(p1, p2, p3):
    """Ângulo em graus no ponto p2.
    
    Args:
        p1: Tupla (x, y) ou ponto inicial
        p2: Tupla (x, y) ou ponto do meio (onde o ângulo é medido)
        p3: Tupla (x, y) ou ponto final
    
    Returns:
        Ângulo em graus entre 0 e 180
    """
    # Calcula os vetores p1->p2 e p3->p2
    a = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
    b = math.atan2(p2[1] - p3[1], p2[0] - p3[0])
    ang = abs(a - b) * 180.0 / math.pi
    return 360 - ang if ang > 180 else ang

def flexao(landmarks):
    """Retorna 'baixo', 'cima' ou 'transicao' baseado no ângulo dos braços.
    
    Usa a média dos ângulos dos dois braços (ombro-cotovelo-punho).
    'cima' = braços estendidos (posição inicial)
    'baixo' = braços flexionados (flexão completa)
    """
    # Ângulo do braço esquerdo (ombro-cotovelo-punho)
    ombro_esq = landmarks[11]
    cotovelo_esq = landmarks[13]
    punho_esq = landmarks[15]
    ang_esq = angulo(
        (ombro_esq.x, ombro_esq.y),
        (cotovelo_esq.x, cotovelo_esq.y),
        (punho_esq.x, punho_esq.y)
    )
    
    # Ângulo do braço direito (ombro-cotovelo-punho)
    ombro_dir = landmarks[12]
    cotovelo_dir = landmarks[14]
    punho_dir = landmarks[16]
    ang_dir = angulo(
        (ombro_dir.x, ombro_dir.y),
        (cotovelo_dir.x, cotovelo_dir.y),
        (punho_dir.x, punho_dir.y)
    )
    
    # Média dos dois ângulos
    ang_total = (ang_esq + ang_dir) / 2
    
    if ang_total > 110:
        return 'cima'  # braços estendidos
    elif ang_total < 40:
        return 'baixo'  # braços flexionados
    return 'transicao'   

def agachamento(landmarks):
    """Retorna 'baixo', 'cima' ou 'transicao'.
    
    Usa a proporção da altura do quadril (hip_rel) - MÉTODO ACADÊMICO.
    Baseado em estudos de detecção de agachamento com MediaPipe.
    'cima' = em pé | 'baixo' = agachado
    """
    # Shoulder = ombro (11 esq, 12 dir) - pega o MAIOR (mais alto na tela)
    shoulder_esq_y = landmarks[11].y
    shoulder_dir_y = landmarks[12].y
    shoulder_y = max(shoulder_esq_y, shoulder_dir_y)
    
    # Hip = quadril (23 esq, 24 dir) - pega o MENOR (mais alto na tela)
    hip_esq_y = landmarks[23].y
    hip_dir_y = landmarks[24].y
    hip_y = min(hip_esq_y, hip_dir_y)
    
    # Ankle = tornozelo (27 esq, 28 dir) - pega o MENOR (mais alto na tela)
    ankle_esq_y = landmarks[27].y
    ankle_dir_y = landmarks[28].y
    ankle_y = min(ankle_esq_y, ankle_dir_y)
    
    # Calcular hip_rel (proporção da altura)
    # Quanto maior hip_rel, mais o cara tá em cima
    hip_rel = (hip_y - shoulder_y) / (ankle_y - shoulder_y)
    
    # Thresholds baseados em estudos de pesquisa
    # VALORES OFICIAIS DOS ESTUDOS:
    # DOWN_TH = 0.55 (entrar no fundo)
    # UP_TH = 0.45 (voltar pra cima)
    if hip_rel > 0.53:  
        return 'baixo'  # em pé
    elif hip_rel < 0.45:  
        return 'cima'  # agachado
    else:
        return 'transicao'  # intermediário

def tricips_frances(landmarks):
    """Retorna 'baixo', 'cima' ou 'transicao' baseado no ângulo do braço direito.
    
    Usa o ângulo formado pelo ombro, cotovelo e punho.
    'cima' = braços estendidos (posição inicial)
    'baixo' = braços flexionados (flexão completa)
    """
    ombro_dir = landmarks[12]
    cotovelo_dir = landmarks[14]
    punho_dir = landmarks[16]
    ang_dir = angulo(
        (ombro_dir.x, ombro_dir.y),
        (cotovelo_dir.x, cotovelo_dir.y),
        (punho_dir.x, punho_dir.y)
    )
    
    if ang_dir > 160:
        return 'cima'  # braços estendidos
    elif ang_dir < 90:
        return 'baixo'  # braços flexionados
    return 'transicao'

def rosca_direta(landmarks):
    """Retorna 'baixo', 'cima' ou 'transicao' baseado no ângulo dos braços.
    
    Usa a média dos ângulos dos dois braços (ombro-cotovelo-punho).
    'cima' = braços estendidos (posição inicial)
    'baixo' = braços flexionados (flexão completa)
    """
    # Ângulo do braço esquerdo (ombro-cotovelo-punho)
    ombro_esq = landmarks[11]
    cotovelo_esq = landmarks[13]
    punho_esq = landmarks[15]
    ang_esq = angulo(
        (ombro_esq.x, ombro_esq.y),
        (cotovelo_esq.x, cotovelo_esq.y),
        (punho_esq.x, punho_esq.y)
    )
    
    # Ângulo do braço direito (ombro-cotovelo-punho)
    ombro_dir = landmarks[12]
    cotovelo_dir = landmarks[14]
    punho_dir = landmarks[16]
    ang_dir = angulo(
        (ombro_dir.x, ombro_dir.y),
        (cotovelo_dir.x, cotovelo_dir.y),
        (punho_dir.x, punho_dir.y)
    )
    
    # Média dos dois ângulos
    ang_total = (ang_esq + ang_dir) / 2
    
    if ang_total > 110:
        return 'cima'  # braços estendidos
    elif ang_total < 30:
        return 'baixo'  # braços flexionados
    return 'transicao'