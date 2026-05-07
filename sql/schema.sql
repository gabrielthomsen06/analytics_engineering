DROP SCHEMA IF EXISTS sales CASCADE;

CREATE SCHEMA sales;

CREATE TABLE sales.clientes (
    id_cliente SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    email VARCHAR(101),
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE sales.produtos (
    id_produto SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    preco DECIMAL(10, 2)
);

CREATE TABLE sales.compras (
    id_compra SERIAL PRIMARY KEY,
    id_cliente INTEGER REFERENCES sales.clientes(id_cliente),
    id_produto INTEGER REFERENCES sales.produtos(id_produto),
    data_compra TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
