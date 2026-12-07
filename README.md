# bom-preco-controle-estoque
MVP de aplicação web monolítica em Python 3.12 e PostgreSQL para controle de estoque, validades e alertas do Mercadinho e Hortifruti Bom Preço.
## Revisão Técnica do MVP
- **Validade (5 a 7 dias):** cálculo de dias até ao vencimento com alerta preventivo na janela de 5 a 7 dias e sinalização de itens críticos ou vencidos.
- **Estoque mínimo e movimentações:** validação para impedir quantidades zero ou negativas, verificar saldo antes de saídas e destacar itens abaixo do estoque mínimo na lista de ação.
- **Arquitetura e testes:** separação entre regras de negócio, fluxo de movimentação e testes automatizados para validar os cenários principais.
