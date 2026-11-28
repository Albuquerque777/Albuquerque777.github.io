-- Uma linha por pedido. Pressupõe pedido único em cada tabela (verificado em teste.py).
WITH pedidos AS (
  SELECT pedido FROM compras UNION SELECT pedido FROM demandas
)
SELECT p.pedido, c.projeto AS projeto_compras, d.projeto AS projeto_demandas,
       c.valor AS valor_compras, d.valor AS valor_demandas,
       CASE
         WHEN c.pedido IS NULL OR d.pedido IS NULL THEN 'sem correspondencia'
         WHEN COALESCE(c.projeto, '') = '' OR COALESCE(d.projeto, '') = '' THEN 'aguardando analise'
         WHEN c.projeto <> d.projeto THEN 'projeto diferente'
         ELSE 'conciliado'
       END AS status
FROM pedidos p
LEFT JOIN compras c ON c.pedido = p.pedido
LEFT JOIN demandas d ON d.pedido = p.pedido
ORDER BY p.pedido;
