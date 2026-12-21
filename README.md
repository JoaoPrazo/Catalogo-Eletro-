# Catálogo Eletro+

## Sobre o projeto

O Catálogo Eletro+ é uma aplicação desenvolvida em Python para gerenciamento de produtos de uma rede de lojas de eletrônicos.

O sistema permite cadastrar, consultar, listar e remover produtos, além de apresentar um relatório com o valor financeiro do estoque separado por categoria.

O projeto foi desenvolvido com o objetivo de praticar os fundamentos da programação em Python e a organização de dados por meio de listas e dicionários.

## Funcionalidades

- **Cadastrar produtos:** adiciona novos produtos ao catálogo.
- **Listar produtos:** apresenta todos os produtos cadastrados.
- **Buscar produtos:** permite pesquisar pelo código ou por parte do nome.
- **Remover produtos:** exclui produtos utilizando o código, mediante confirmação.
- **Relatório de estoque:** calcula o valor total dos produtos em estoque, agrupando os resultados por categoria.

## Regras de cadastro

Para manter a consistência das informações, o sistema possui as seguintes validações:

- O código de cada produto deve ser único.
- O preço unitário deve ser maior que zero.
- A quantidade em estoque deve ser um número inteiro e não negativo.
- A categoria deve pertencer à lista de categorias permitidas.
- O nome do produto não pode ficar vazio.

## Categorias disponíveis

O sistema trabalha inicialmente com quatro categorias:

- Eletrodomésticos
- Acessórios
- Eletrônicos
- Informática

## Produtos iniciais

O catálogo inicia com 10 produtos de exemplo, distribuídos entre as quatro categorias.

Os produtos são carregados automaticamente quando o programa é executado.

## Tecnologias e conceitos utilizados

- Python 3
- Listas
- Dicionários
- Funções
- Estruturas condicionais (`if`, `elif` e `else`)
- Estruturas de repetição (`for` e `while`)
- Métodos de listas e strings
- Validação de dados
- Dicionário acumulador

## Como executar

1. Certifique-se de possuir o Python 3 instalado.
2. Clone o repositório ou faça o download dos arquivos.
3. Abra o terminal na pasta do projeto.
4. Execute o comando:

```bash
python catalogo.py
```

Caso necessário, utilize:

```bash
python3 catalogo.py
```

## Exemplo de utilização

Abaixo, um exemplo de cadastro de produto pelo terminal:

```text
========== CATALOGO ELETRO+ ==========
1 - Cadastrar produto
2 - Listar produtos
3 - Buscar produtos
4 - Remover produto
5 - Relatório de estoque
6 - Sair
======================================

Escolha uma opção: 1

Digite o código: 011
Digite o nome do produto: Monitor Gamer
Digite o valor unitário: R$1200
Digite a quantidade em estoque: 10

Categorias disponíveis:
- Eletrodomésticos
- Acessórios
- Eletrônicos
- Informática

Digite a categoria: Informática

Produto cadastrado com sucesso!
```

## Relatório de estoque

O relatório calcula o valor financeiro dos produtos disponíveis utilizando a seguinte fórmula:

**Valor em estoque = Preço unitário × Quantidade disponível**

Os valores são agrupados por categoria utilizando um dicionário acumulador.

Dessa forma, é possível visualizar o valor total armazenado em cada categoria e o valor total do estoque.

## Organização do código

O projeto foi estruturado em funções com responsabilidades específicas, facilitando a manutenção e a compreensão do programa.

Nenhuma função ultrapassa o limite de 30 linhas estabelecido na atividade.

As funções auxiliares são utilizadas para separar as validações e reaproveitar operações de busca e exibição de produtos.

## Limitações

Os dados são armazenados em memória por meio de uma lista de dicionários.

Assim, os produtos cadastrados ou removidos durante a execução não são mantidos após o encerramento do programa.

O sistema também pressupõe que os valores numéricos sejam digitados corretamente nos campos de preço e estoque.

## Objetivo educacional

Projeto desenvolvido para praticar fundamentos da programação em Python, com foco em estruturas de dados, modularização, validação de informações, estruturas de repetição e desenvolvimento de aplicações interativas pelo terminal.