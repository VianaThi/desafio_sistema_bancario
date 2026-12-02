# Sistema Bancário em Python

Projeto desenvolvido em Python para simular as operações básicas de uma conta bancária via terminal, com foco em lógica de programação, validação de regras de negócio e formatação de saída.

## Funcionalidades

- **Depositar:** aceita apenas valores positivos, atualiza o saldo e registra a movimentação no extrato.
- **Sacar:** realiza saques respeitando as seguintes regras:
  - Não permite valores negativos ou iguais a zero.
  - Verifica se há saldo suficiente na conta.
  - Limite máximo de **R$ 500,00** por saque.
  - Limite de **3 saques diários**.
- **Extrato:** lista todos os depósitos e saques realizados e exibe o saldo atual formatado em `R$ xxx.xx`.
- **Saldo:** permite consultar rapidamente o saldo atual da conta.
- **Interface no terminal:** menu interativo em loop contínuo com feedback colorido (códigos ANSI) e pausas entre telas.

## Tecnologias Utilizadas

- Python 3 (biblioteca padrão `time`)

## Como Executar

1. Certifique-se de ter o **Python 3** instalado na máquina.
2. Baixe ou clone este repositório.
3. No terminal, navegue até a pasta do projeto e execute:

```bash
python sistema_bancario.py
