SELECT
    c.nome,
    COUNT(p.id_compra) AS total_compras,
    SUM(pr.preco)      AS total_gasto
FROM sales.clientes c
JOIN sales.compras  p  ON c.id_cliente = p.id_cliente
JOIN sales.produtos pr ON p.id_produto = pr.id_produto
GROUP BY c.nome;
