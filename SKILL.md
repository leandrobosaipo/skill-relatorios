---
name: relatorios
description: Cria e atualiza relatórios de andamento, publicação, projetos e resultados em formato visual. Use quando o usuário pedir relatório, painel de status, linha do tempo ou atualização de relatório. Ofereça os modelos disponíveis e aceite novos modelos fornecidos pelo usuário.
---

# Relatórios

1. Identifique objetivo, público e fontes. Consulte as evidências atuais disponíveis quando o relatório tratar de estado atual. Registre data da consulta e diferencie concluído, em andamento, pendente e bloqueado.
2. Consulte `references/modelos.md`. Apresente as opções e recomende uma conforme o objetivo. Pergunte qual o usuário prefere. Se ele já escolheu um modelo ou pediu continuidade no mesmo, use-o diretamente. Quando for útil entregar sem esperar, produza uma versão inicial com o modelo recomendado.
3. Use `assets/painel-status.html` para o estado atual, `assets/evolucao-timeline.html` para a evolução cronológica vertical, `assets/project-milestone-timeline.html` para marcos em barras horizontais ou `assets/devops-release-readiness.html` para prontidão técnica de publicação. Preencha os campos com evidências e adapte os marcos. Use contagens reais. Só mostre percentuais quando houver base de cálculo. Identifique métricas ausentes e não invente datas ou previsões.
4. Entregue o relatório visual em HTML autocontido quando couber, com link para o arquivo. Resuma no chat o status e as ações seguintes. Respeite o formato explicitamente solicitado pelo usuário.
5. Ao adicionar um modelo, atualize o arquivo em `assets/`, o catálogo em `references/modelos.md`, a tabela de escolha e o print em `README.md` e `previews/`, além destas instruções. Confira que nomes e links coincidem. Preserve modelos anteriores e use dados fictícios nos prints públicos. Publique quando autorizado.

## Relatório completo

Quando o usuário pedir uma atualização completa, preencha separadamente os cinco templates originais, preservando o CSS e a estrutura de cada um. Use `scripts/combinar.py` com `--titulo`, `--status`, `--evolucao`, `--marcos`, `--devops`, `--decisao` e `--saida` para reunir os HTMLs em um arquivo navegável baseado em `assets/relatorio-completo.html`. Cada argumento de página recebe o caminho do HTML preenchido. Use páginas autocontidas, com detalhes e fontes. As páginas incorporadas isolam seus estilos. Ofereça os modelos individuais quando o usuário quiser uma visão específica.

## Apresentação

Para avaliar uma decisão de avançar, use `assets/go-no-go.html`. Apresente evidências favoráveis, impedimentos e condições para avançar. Identifique se a decisão é oficial ou uma recomendação baseada nas provas.

Use português simples, boa leitura em celular, contraste suficiente e rótulos de status além das cores. Identifique limitações e fontes. Mantenha dados privados fora de exemplos públicos.
