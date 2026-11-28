# Reconciliação de chaves entre duas bases

Exemplo didático com **dados inventados**. Encontrar a mesma chave nas duas tabelas não basta: o projeto também precisa coincidir.

- `compras.csv`, `demandas.csv`: entradas
- `reconciliacao.sql`: classifica cada pedido (SQL padrão)
- `teste.py`: executa em SQLite e confere (`python teste.py`)

| Status | Regra |
|---|---|
| conciliado | pedido e projeto iguais |
| projeto diferente | pedido igual, projeto diferente |
| aguardando analise | pedido igual, projeto vazio em uma das bases |
| sem correspondencia | pedido em uma base só |

Somando tudo que o join encontra: 4.960. Somando só o conciliado: 2.050. A regra não compara valores entre as bases.
