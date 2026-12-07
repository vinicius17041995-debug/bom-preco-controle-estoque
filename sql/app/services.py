from datetime import date


def validar_quantidade(quantidade: int) -> int:
    if isinstance(quantidade, bool) or not isinstance(quantidade, int) or quantidade <= 0:
        raise ValueError("A quantidade deve ser um numero inteiro maior que zero.")
    return quantidade


def dias_para_vencer(data_validade: date, data_referencia: date | None = None) -> int:
    hoje = data_referencia or date.today()
    return (data_validade - hoje).days


def classificar_alerta_validade(data_validade: date, data_referencia: date | None = None) -> str:
    dias = dias_para_vencer(data_validade, data_referencia)
    if dias < 0:
        return "vencido"
    if 5 <= dias <= 7:
        return "alerta_5_7_dias"
    if 0 <= dias < 5:
        return "urgente"
    return "regular"


def avaliar_status_item(
    nome_produto: str,
    codigo_lote: str,
    saldo_atual: int,
    estoque_minimo: int,
    data_validade: date,
    data_referencia: date | None = None,
) -> dict:
    status_validade = classificar_alerta_validade(data_validade, data_referencia)
    estoque_critico = saldo_atual < estoque_minimo
    precisa_acao = estoque_critico or status_validade in {"alerta_5_7_dias", "urgente", "vencido"}

    return {
        "produto": nome_produto,
        "lote": codigo_lote,
        "saldo_atual": saldo_atual,
        "estoque_minimo": estoque_minimo,
        "dias_para_vencer": dias_para_vencer(data_validade, data_referencia),
        "status_validade": status_validade,
        "estoque_critico": estoque_critico,
        "precisa_acao": precisa_acao,
    }


def gerar_lista_de_acao(itens_avaliados: list[dict]) -> list[str]:
    lista_acao: list[str] = []
    for item in itens_avaliados:
        if not item.get("precisa_acao"):
            continue
        motivos = []
        if item.get("estoque_critico"):
            motivos.append(f"estoque critico ({item['saldo_atual']}/{item['estoque_minimo']})")
        if item.get("status_validade") == "alerta_5_7_dias":
            motivos.append(f"vence em {item['dias_para_vencer']} dias (janela 5-7 dias)")
        elif item.get("status_validade") == "urgente":
            motivos.append(f"vence em {item['dias_para_vencer']} dias (urgente)")
        elif item.get("status_validade") == "vencido":
            motivos.append("lote vencido")
        lista_acao.append(f"{item['produto']} [Lote {item['lote']}]: " + " | ".join(motivos))
    return lista_acao
