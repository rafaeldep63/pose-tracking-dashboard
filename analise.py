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
