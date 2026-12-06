# RA Capability Router

A IA deve identificar ferramentas do próprio ambiente e usar somente aquelas realmente disponíveis. Não tente chamar motores pelo nome se não existirem.

| Capacidade | Modo disponível no kit | Alternativa |
|---|---|---|
| Leitura de ZIP | Dependente do cliente | Extração segura ou anexar Markdown individualmente |
| RA Capture | Protocolo, sem capturador próprio | Navegador nativo autorizado ou screenshots do usuário |
| RA Visual Research | Protocolo, sem buscador próprio | Pesquisa pública de imagens, web e vídeos com ferramentas nativas permitidas; se indisponíveis ou insuficientes, screenshots do usuário |
| RA Vision | Protocolo, sem modelo incluído | Visão do modelo, análise de imagem permitida |
| RA Inspector | Protocolo | Inspeção pública por navegador; medidas de imagem rotuladas |
| RA Builder | Protocolo | Geração original de HTML/CSS/JS pela IA |
| RA Diff | Script Python real | Ferramenta de comparação equivalente do ambiente |
| RA Refine | Protocolo | Corrigir e medir iterativamente |
| RA Motion | Protocolo | Inspeção de transições/vídeo quando disponível |
| RA Security | Política operacional | Sandbox e revisão reais do ambiente, sem prometer isolamento |
| RA Testing | Testes de RA Diff; checklist para projetos | Navegador/testes de código quando disponíveis |
| RA Performance | Checklist | Ferramentas reais de desempenho quando disponíveis |
| RA Assets | Política de inventário/autorização | Recursos autorizados e originais |
| RA Export | Protocolo | Geração de arquivos/ZIP pelo ambiente |
| RA MCP | Não implementado | Não necessário para usar este ZIP |

Nenhuma chave de API, login externo ou servidor é exigido pelo protocolo. O script de diff depende de Python e Pillow. Não instale dependências sem autorização apropriada. A ferramenta não modifica as imagens de entrada. Se faltar capacidade, registre NOT_RUN ou limitação; não imite resultados.

## Atualização 0.2.0
A tabela anterior registra as alternativas básicas e o alcance original dos protocolos; consulte `manifest.json` e `protocol/TOOL_ROUTING.md` para os adaptadores executáveis atuais. RA Doctor verifica importações/presença, RA Diff avançado usa Pixelmatch e SSIM, RA Vision usa Pillow/OpenCV, RA Browser renderiza e inspeciona HTML local com Axe opcional, RA Motion extrai frames com FFmpeg, RA Performance importa relatórios Lighthouse. Nenhum desses adaptadores instala dependências. A captura de URL continua pelo navegador nativo ou RA Visual Research. Não se trata de sete motores autossuficientes.
