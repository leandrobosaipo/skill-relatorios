# Relatórios

Peça “gere um relatório do projeto” ou use `$relatorios` para indicar a skill no Codex.

## Escolher um modelo

| Modelo | Quando usar | Exemplo de pedido |
|---|---|---|
| Painel de status | Ver o estado atual e as pendências | $relatorios gere um painel de status da publicação |
| Evolução da linha do tempo | Mostrar como o projeto avançou e quais decisões ocorreram | $relatorios mostre a evolução da implantação |
| Project Milestone Timeline Infographic | Comparar marcos em barras horizontais | $relatorios mostre os marcos em barras |
| DevOps Release Readiness Dashboard | Conferir testes, infraestrutura e impedimentos da publicação | $relatorios mostre a prontidão técnica da versão |
| Go / No Go | Avaliar se é possível avançar com a entrega | $relatorios gere a decisão Go / No Go da publicação |
| Relatório completo | Acompanhar a meta com todas as visões integradas | $relatorios atualize a janela principal em relatório completo |

Para conhecer as opções, pergunte “Quais modelos de relatório estão disponíveis?”. Para trocar, diga “Refaça como linha do tempo”. Para incluir outro, envie uma referência e diga “Adicione este modelo à skill de relatórios”.

## Prévia dos modelos

### 1. Painel de status

Veja rapidamente o estado atual, os indicadores e as pendências.

![Prévia do painel de status](previews/painel-status.png)

### 2. Evolução da linha do tempo

Acompanhe decisões, correções e próximos marcos em sequência vertical.

![Prévia da evolução da linha do tempo](previews/evolucao-timeline.png)

### 3. Project Milestone Timeline Infographic

Compare marcos em barras horizontais. Use datas verificadas para posicionar barras quando houver cronograma disponível. Sem datas, use estados e sequência.

![Prévia dos marcos horizontais](previews/project-milestone-timeline.png)

Exemplo de pedido `$relatorios mostre os marcos do projeto em barras horizontais`.

### 4. DevOps Release Readiness Dashboard

Visão técnica da prontidão para publicar, com indicadores, testes, infraestrutura, riscos e próximos marcos.

![Prévia do dashboard DevOps](previews/devops-release-readiness.png)

Exemplo de pedido `$relatorios mostre a prontidão técnica da publicação`.

### 5. Go / No Go

Compare evidências favoráveis e impedimentos. A decisão indica o que precisa acontecer para avançar.

![Prévia Go / No Go](previews/go-no-go.png)

Exemplo de pedido `$relatorios avalie se a publicação está pronta para avançar`.

### 6. Relatório completo

Reúne cinco páginas dedicadas ao painel, marcos horizontais, evolução vertical, prontidão técnica e decisão Go / No Go. Cada página conserva o desenho e as cores do template original. O documento inclui navegação.

![Prévia do relatório completo](previews/relatorio-completo.png)

Exemplo de pedido `$relatorios atualize a janela principal em relatório completo`.

As imagens usam dados fictícios para demonstrar o layout.


## Instalação

Copie a pasta da skill para `~/.codex/skills/relatorios` no ambiente Codex. Reabra a sessão se a skill ainda não aparecer.
