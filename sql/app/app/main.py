from datetime import date
from app.services import avaliar_status_item, gerar_lista_de_acao, validar_quantidade


def registrar_movimentacao(saldo_atual: int, tipo: str, quantidade: int) -> int:
    qtd_valida = validar_quantidade(quantidade)
    tipo_normalizado = tipo.strip().lower()

    if tipo_normalizado == "entrada":
        return saldo_atual + qtd_valida
    if tipo_normalizado == "saida":
        if qtd_valida > saldo_atual:
            raise ValueError("Quantidade de saida maior que o saldo disponivel em estoque.")
        return saldo_atual - qtd_valida
    raise ValueError("Tipo de movimentacao invalido. Use 'entrada' ou 'saida'.")


def resumir_painel_estoque(registros: list[dict], data_referencia: date | None = None) -> dict:
    avaliacoes = [
        avaliar_status_item(
            nome_produto=reg["produto"],
            codigo_lote=reg["lote"],
            saldo_atual=reg["saldo_atual"],
            estoque_minimo=reg["estoque_minimo"],
            data_validade=reg["data_validade"],
            data_referencia=data_referencia,
        )
        for reg in registros
    ]

    return {
        "total_itens": len(avaliacoes),
        "alertas_5_7_dias": sum(1 for a in avaliacoes if a["status_validade"] == "alerta_5_7_dias"),
        "estoque_critico": sum(1 for a in avaliacoes if a["estoque_critico"]),
        "lista_acao": gerar_lista_de_acao(avaliacoes),
    }
