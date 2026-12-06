# RA Workflow — sessão de engenharia visual

Use `templates/session.json` para registrar o estado, quando houver acesso a arquivos. Estado é um registro de trabalho, não memória automática. Continue somente a partir das evidências disponíveis. Os nomes abaixo são estágios do protocolo; consulte o manifesto para saber quais são ferramentas implementadas.

| Fase | Entrada | Evidência / saída | Condição para avançar |
|---|---|---|---|
| INIT | ZIP, referência, pedido | escopo e matriz de capacidades | referência suficiente ou solicitação objetiva |
| SCOPE | referência e permissões | decisões de segurança, substituições | escopo permitido |
| CAPTURE | navegador ou arquivos | capturas com viewport, estado e origem | evidência disponível ou limitação registrada |
| VISUAL_RESEARCH (condicional) | URL inacessível ou captura insuficiente | referências públicas verificadas, fontes e lacunas | evidência suficiente ou solicitação de prints faltantes |
| ANALYZE | capturas/DOM público/vídeo | medidas, estimativas rotuladas, inventário | composição compreendida |
| BUILD | especificação autorizada | código original completo | revisão estática inicial |
| RENDER | artefato revisado | capturas equivalentes | navegador disponível ou NOT_RUN |
| DIFF | pares de imagens comparáveis | métricas, diff, overlay, regiões | dimensões iguais e condições registradas |
| REFINE | divergências | alterações e comparação antes/depois | melhora verificada ou mudança revertida |
| VALIDATE | projeto e requisitos | testes e revisão de segurança | problemas críticos resolvidos ou entrega limitada claramente indicada |
| EXPORT | resultados permitidos | projeto, relatório, arquivos, instruções | não publicar sem autorização |

## Ciclo de refinamento
Se CAPTURE falhar ou cobrir apenas parte da referência, aplique `protocol/VISUAL_RESEARCH.md` antes de ANALYZE e antes de solicitar novas capturas, quando pesquisa for disponível e permitida. Distinga capturas próprias, referências externas, evidências históricas e estimativas. Compare apenas pares compatíveis; não atribua ao site atual métricas obtidas de imagens antigas ou de terceiros.

1. Ordene diferenças por impacto visual, funcional, acessibilidade e segurança.
2. Faça alterações focadas, preservando versão anterior. Não altere material substituído para aumentar artificialmente a métrica.
3. Reexecute a captura e compare nas mesmas condições, inclusive outras viewports afetadas.
4. Registre a métrica por par, alterações, problemas e regressões; não confunda média com resultado de uma única resolução.
5. Use limite inicial sugerido de três rodadas de refinamento por sessão e adapte ao pedido e recursos do ambiente. Termine se atingir o critério, houver regressões não resolvidas, faltar ferramenta ou acabar o orçamento de execução. Não prometa novas rodadas fora do turno.

## Matriz de viewport padrão
Desktop 1920×1080; notebook 1366×768; tablet 768×1024; mobile 390×844. Uma screenshot full page pode ter altura maior. Registre se captura é viewport ou full page, DPR/escala, navegador, fonte, estado, orientação, timestamp quando relevante e se animações estão ativas. Não invente valores ausentes.

## Registro de testes
Use PASS, FAIL, NOT_RUN, NOT_APPLICABLE. Para cada teste, informe procedimento e evidência; uma inspeção estática não é teste de navegador. Não informe percentual não medido. Se não puder gerar artefato, entregue o que for possível e descreva as limitações.

## Roteamento avançado 0.2.0
Aplique `protocol/TOOL_ROUTING.md` em INIT e nas fases subsequentes. Registre diagnóstico, modalidade e capacidades realmente executadas. Em RENDER use RA Browser para HTML local autocontido quando compatível; em DIFF, preserve RGB e acrescente métricas distintas; em VALIDATE, Axe opcional e relatórios Lighthouse importados não substituem testes reais. O ciclo de refinamento e a prioridade da segurança permanecem inalterados.
