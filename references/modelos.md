# Modelos disponíveis

## Painel de status

Arquivo `assets/painel-status.html`. Indicado para publicação, projetos e acompanhamento de tarefas. Usa cabeçalho azul escuro, cartões coloridos, tabela de marcos e dois blocos de resumo. Pergunte se o usuário deseja esse formato quando ainda não tiver escolhido.

## Evolução da linha do tempo

Arquivo `assets/evolucao-timeline.html`. Indicado para contar a evolução de um projeto, decisões, falhas, correções e entregas em ordem. Usa linha vertical, cartões alternados, cores de estado e próximos marcos. Repita os blocos `event` conforme a quantidade de marcos. Ajuste as classes `wait` e `future` para andamento e pendência. Numere os marcos ou use datas comprovadas.

## Project Milestone Timeline Infographic

Arquivo `assets/project-milestone-timeline.html`. Use para comparar marcos em barras horizontais coloridas. Cada linha usa `row`, `label`, `track` e `bar`. Ajuste largura e posição das barras conforme datas verificadas. Sem datas, use marcos de largura uniforme com rótulos de estado e identifique a escala como sequência de etapas. A classe `active` destaca andamento e `future` indica pendência.

## DevOps Release Readiness Dashboard

Arquivo `assets/devops-release-readiness.html`. Use para mostrar prontidão de uma versão, testes, infraestrutura, riscos e marcos. Preencha os cartões e blocos com evidências. Use barras apenas quando houver medida e denominador conhecidos. Para dados ausentes, escreva “sem medição”. O relatório pode incluir tabelas de testes e gráficos de séries quando houver histórico comparável.

## Go / No Go

Arquivo `assets/go-no-go.html`. Use para avaliar se uma entrega pode avançar. Preencha evidências favoráveis, impedimentos e condições para aprovação. Identifique a decisão oficial quando existir. Na ausência dela, rotule o resultado como recomendação.

## Relatório completo

Arquivo `assets/relatorio-completo.html`. Entrega um documento com cinco páginas dedicadas a Painel de status, Evolução da linha do tempo, Project Milestone Timeline, DevOps Release Readiness e Go / No Go. Cada página mantém seu CSS original. Preencha os templates e use `scripts/combinar.py --help` para reuni-los em um HTML navegável.

## Como escolher

Ofereça os seis modelos quando não houver escolha. Use Painel de status para visão rápida, Evolução da linha do tempo para decisões em ordem, Project Milestone Timeline para comparar marcos, DevOps Release Readiness Dashboard para prontidão técnica, Go / No Go para decidir se a entrega pode avançar e Relatório completo para combinar as visões.

## Adicionar modelos

Registre aqui o nome, arquivo, finalidade e instruções de preenchimento de cada novo modelo. Use nomes de arquivo distintos em `assets/`. Preserve a escolha do usuário e retire dados privados dos exemplos compartilhados.
