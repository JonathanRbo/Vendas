# Sistema de Vendas

Sistema de gerenciamento de vendas via terminal, feito em Python com MySQL.

## Funcionalidades

- Cadastrar produtos (nome e preco)
- Listar produtos cadastrados
- Registrar vendas (calcula total automaticamente)
- Listar historico de vendas
- Resumo com total geral de vendas

## Requisitos

- Python 3.x
- MySQL Server rodando em `localhost`
- Biblioteca `mysql-connector-python`

## Instalacao

```bash
pip install mysql-connector-python
```

## Configuracao

No arquivo `app.py`, linha 7, coloque sua senha do MySQL se necessario:

```python
SENHA = ""  # coloque sua senha aqui
```

## Como usar

```bash
python app.py
```

O sistema cria automaticamente o banco `vendas_db` e as tabelas `produtos` e `vendas` na primeira execucao.

### Menu

```
1 - Cadastrar produto
2 - Listar produtos
3 - Registrar venda
4 - Listar vendas
5 - Resumo de vendas
0 - Sair
```

## Estrutura do banco

**produtos**: id, nome, preco
**vendas**: id, produto_id, quantidade, total, data_venda
