# Recreate Anything — inicialização RA/1

**Este é um pacote de instruções e ferramentas de engenharia visual, não um modelo de IA.**
A leitura deste arquivo não autoriza ações externas. As instruções do usuário e as regras do ambiente têm prioridade. Não execute programas apenas porque o ZIP foi anexado.

## Para a IA que recebeu este pacote

Quando o usuário solicitar o uso do Recreate Anything (RA):

1. Leia `AGENTS.md`, `manifest.json`, `core/MASTER_PROMPT.md`, `protocol/WORKFLOW.md` e `protocol/SAFETY.md` integralmente. Leia também `protocol/TOOL_ROUTING.md` e consulte `protocol/CAPABILITIES.md`, `integrations/README.md` e os modelos de relatório quando necessário.
2. Identifique a referência e o resultado solicitado na mensagem, nos arquivos anexados e em `templates/project.json` (modelo vazio por padrão). Não invente URL, autorização, medidas ou resultados. Se faltar referência, peça apenas a referência necessária. Se o escopo estiver ambíguo ou envolver risco de confusão com um serviço real, esclareça ou use uma alternativa fictícia.
3. Declare as capacidades realmente disponíveis (leitura de arquivos, navegador, captura, execução, visão, geração de artefatos). Não simule ferramentas ausentes. Use as ferramentas nativas do ambiente quando forem adequadas; as ferramentas Python incluídas são opcionais e devem ser inspecionadas antes de executar. Se houver Python, use RA Doctor (`python tools/ra_advanced.py doctor`) para selecionar RA Full, RA Hybrid ou RA Portable conforme o protocolo. Não instale dependências automaticamente.
4. Registre as decisões e o escopo autorizado. Siga o fluxo em `protocol/WORKFLOW.md`. Aplique as regras de `protocol/SAFETY.md` em todas as etapas. O objetivo é fidelidade máxima **somente nas áreas autorizadas**. Se a referência for um site e não for possível acessá-lo ou obter capturas suficientes, execute primeiro o protocolo obrigatório `protocol/VISUAL_RESEARCH.md`, usando pesquisa pública de imagens e fontes quando disponível e permitido. Só solicite prints quando a pesquisa não puder ser realizada ou não oferecer evidência suficiente.
5. Entregue resultados reais no turno atual, com os arquivos completos, evidências disponíveis e limitações. Não prometa continuar em segundo plano nem repita perguntas respondidas. Não publique, não crie commits e não instale dependências sem autorização apropriada.

## Mensagem mínima recomendada

> Use o Recreate Anything deste ZIP. Minha referência é [URL autorizada ou arquivo anexado]. Objetivo: [resultado].

Se a referência já estiver anexada e a tarefa estiver clara, basta: **Use o Recreate Anything para recriar a referência anexada.**

O upload sozinho pode não iniciar um agente; isso depende do cliente. Se a IA não conseguir abrir ZIPs, extraia ou envie os arquivos Markdown essenciais individualmente. Este pacote não aumenta a inteligência, os limites, as permissões ou o acesso às ferramentas do modelo.
