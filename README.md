# Sistema de Controle de Qualidade - Protótipo Python

## Descrição
Protótipo em Python que automatiza inspeção de peças, armazenamento de peças aprovadas em caixas e geração de relatórios consolidados.

Funcionalidades:
- Inspeção automática de peças com regras para peso, cor e comprimento.
- Organização de peças aprovadas em caixas com capacidade configurável (padrão: 10 peças por caixa).
- Menu interativo com opções para cadastrar, listar, remover, listar caixas fechadas e gerar relatório.

## Como rodar (passo a passo)
1. Tenha Python 3.8+ instalado.
2. Clone ou baixe este repositório.
3. Abra terminal na pasta do projeto.
4. Execute: python controle_qualidade.py

5. Siga as instruções do menu.

## Opções do menu

1. Cadastrar nova peça — digite ID, peso (float), cor (string) e comprimento (float). O sistema mostrará se a peça foi aprovada e, se sim, a adicionará à caixa.

2. Listar peças aprovadas/reprovadas — imprime listas separadas.

3. Remover peça cadastrada — informe o ID; a peça será removida do sistema (se estiver em uma caixa, será removida também).

4. Listar caixas fechadas — mostra caixas que atingiram capacidade.

5. Gerar relatório final — imprime resumo, detalhes das reprovações e status das caixas.

6. Sair — encerra o sistema.# quality-control-python
