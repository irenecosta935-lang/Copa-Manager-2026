# Copa Manager 2026

Sistema de consulta e gestão de dados da Copa do Mundo FIFA 2026, em Python.
Disciplina: Algoritmos e Programação — Prof. Rogério Silva — IFPI.

## Como rodar

1. Coloque todos os arquivos `.py` na mesma pasta:
   - `main.py`
   - `selecoes.py`
   - `jogadores.py`
   - `partidas.py`
   - `persistencia.py`
   - `utils.py`

2. Abra o terminal nessa pasta e execute:

   ```
   python main.py
   ```

3. Use o menu numerado pra navegar entre as opções de Seleções, Jogadores e Partidas.

## Arquivos de dados

O programa cria e usa automaticamente três arquivos de texto, na mesma pasta:

- `selecoes.txt`
- `jogadores.txt`
- `partidas.txt`

Eles não precisam existir antes da primeira execução. Se não existirem, o programa
começa com listas vazias e cria os arquivos quando você salvar (opção 12 do menu, ou
automaticamente quando sair pela opção 0).

## Estrutura do código

- `main.py` — menu principal e laço do programa (quase sem lógica própria)
- `selecoes.py` — cadastro, listagem, busca, filtro e ordenação de seleções
- `jogadores.py` — cadastro, listagem, filtros, ordenação e consultas de map/filter/reduce de jogadores
- `partidas.py` — cadastro, listagem, filtro por fase, reduce e cálculo da classificação por grupo
- `persistencia.py` — carregar e salvar os arquivos `.txt`
- `utils.py` — funções auxiliares de entrada (`ler_inteiro`) e exibição (`mostrar_titulo`)

## Relacionamento entre os dados

Cada jogador guarda apenas o `selecao_id` da seleção a que pertence (não o nome).
Cada partida guarda o `selecao_casa_id` e o `selecao_fora_id` das duas seleções que
jogaram. Pra mostrar nomes em vez de ids, o programa busca a seleção correspondente
pelo id (função `buscar_selecao_por_id`, em `selecoes.py`).