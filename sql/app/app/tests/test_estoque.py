from datetime import date, timedelta
import pytest

from app.main import registrar_movimentacao, resumir_painel_estoque
from app.services import classificar_alerta_validade, validar_quantidade


def test_alerta_janela_5_a_7_dias():
    hoje = date(2026, 12, 7)
    assert classificar_alerta_validade(hoje + timedelta(days=5), hoje) == "alerta_5_7_dias"
    assert classificar_alerta_validade(hoje + timedelta(days=6), hoje) == "alerta_5_7_dias"
    assert classificar_alerta_validade(hoje + timedelta(days=7), hoje) == "alerta_5_7_dias"


def test_rejeita_quantidade_zero_ou_negativa():
    with pytest.raises(ValueError):
        validar_quantidade(0)
    with pytest.raises(ValueError):
        validar_quantidade(-3)


def test_fluxo_entrada_saida_e_lista_acao():
    hoje = date(2026, 12, 7)
    saldo_apos_entrada = registrar_movimentacao(10, "entrada", 5)
    saldo_apos_saida = registrar_movimentacao(saldo_apos_entrada, "saida", 12)
    assert saldo_apos_saida == 3

    painel = resumir_painel_estoque(
        [
            {
                "produto": "Tomate Italiano",
                "lote": "L-101",
                "saldo_atual": saldo_apos_saida,
                "estoque_minimo": 6,
                "data_validade": hoje + timedelta(days=6),
            }
        ],
        data_referencia=hoje,
    )
    assert painel["alertas_5_7_dias"] == 1
    assert painel["estoque_critico"] == 1
    assert len(painel["lista_acao"]) == 1
