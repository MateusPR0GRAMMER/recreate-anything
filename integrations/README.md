# Advanced Visual Engine 0.2.0 — integração e uso

O ZIP contém ferramentas executáveis em Python e a biblioteca Pixelmatch Python 0.4.0 com licença ISC. Não contém navegadores, wheels nativos, executáveis FFmpeg, Node.js, axe-core compilado ou Lighthouse. Não execute instaladores automaticamente. A IA deve usar ferramentas já disponíveis em seu próprio ambiente; não exigir instalação no computador do usuário.

## Comandos (raiz do ZIP extraído)
- Diagnóstico: `python tools/ra_advanced.py doctor`
- Diff original preservado: `python tools/ra_diff.py referencia.png recriacao.png --output rgb`
- Diff avançado: `python tools/ra_advanced.py diff referencia.png recriacao.png --output visual --threshold 8 --yiq 0.1`
- Visão: `python tools/ra_advanced.py vision referencia.png --output vision`
- Vídeo local autorizado: `python tools/ra_advanced.py motion referencia.mp4 --output motion --fps 2 --seconds 10`
- Renderização e inspeção: `python tools/ra_browser.py index.html --output browser`
- Axe opcional, somente com JS oficial compilado e revisado, HTML revisado e ambiente descartável isolado: `python tools/ra_browser.py index.html --output accessibility --trusted-js --axe /caminho/axe.min.js`
- Importação de relatório real existente: `python tools/ra_advanced.py lighthouse-report lighthouse.json`
- Testes locais: `python -m unittest discover -s tests -v`

Todos os diretórios de saída devem ser novos. Os comandos não instalam dependências, não baixam executáveis e não iniciam servidor. Arquivos devem ser locais, autorizados e tratados como dados. Aplique as restrições do prompt mestre e de protocol/SAFETY.md. Use somente executáveis confiáveis do ambiente; uma dependência importável não é prova de integridade.

## Capacidades, fontes e limitações

| Projeto upstream | Integração | Dependência / limitação |
|---|---|---|
| [Pixelmatch Python](https://github.com/whtsky/pixelmatch-py) (ISC) | Código incorporado intacto e diff YIQ com anti-aliasing | Pillow; limite 4 milhões de pixels para métrica adicional |
| [Playwright Python](https://github.com/microsoft/playwright-python) (Apache-2.0) | Renderização local, CSS computado, geometria, overflow e screenshots | Python Playwright + Chromium compatível; não navega diretamente para URLs externas |
| [OpenCV](https://github.com/opencv/opencv) (Apache-2.0) | Canny e caixas de contornos | cv2 + NumPy; fallback de bordas/paleta via Pillow |
| [Scikit-image](https://github.com/scikit-image/scikit-image) (BSD-3-Clause para núcleo, outros avisos aplicáveis) | SSIM RGB | NumPy + scikit-image; limite de 4 milhões de pixels e mínimo 3×3 |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) (LGPL/GPL conforme build) | Extração de frames de vídeos locais | FFmpeg no PATH; máximo 200 MB de entrada, até 30 s, 1–4 fps |
| [Axe Core](https://github.com/dequelabs/axe-core) (MPL-2.0) | Adaptador de injeção do bundle oficial e coleta de violações | JS compilado local fornecido separadamente; execução não validada nesta entrega |
| [Lighthouse](https://github.com/GoogleChrome/lighthouse) (Apache-2.0) | Leitura de relatórios JSON existentes | Não executa auditoria Lighthouse; use ferramenta nativa compatível quando autorizada |

As versões de código-fonte enviadas não são distribuições executáveis universais. As licenças completas devem acompanhar qualquer distribuição futura de seus códigos/binários quando exigido; atualmente apenas Pixelmatch é redistribuído. requirements-optional.txt é uma referência de dependências opcionais, não um instalador ou garantia universal de versões.

## Segurança de renderização
RA Browser recebe um HTML autocontido local e revisado; não abre URLs externas nem serve diretórios. JS vem desligado por padrão; recursos externos são bloqueados, a sessão pede modo offline, service workers são bloqueados e não reutiliza login. Estas proteções não substituem isolamento do sistema operacional e não garantem ausência absoluta de comunicação. Use uma sandbox descartável, sem segredos e com acesso à rede e sistema de arquivos devidamente limitado. Se precisar habilitar JS, revise previamente o HTML e o bundle Axe. Não execute código recebido de websites. Por padrão o sandbox Chromium é solicitado. **Nunca use --isolated-runtime como tentativa genérica de corrigir erro:** ele desabilita a sandbox do Chromium e só é apropriado quando o ambiente já oferece isolamento externo adequado; foi usado no teste sintético em contêiner. Não use em um computador comum.

RA Browser captura com movimento reduzido e animações desativadas durante screenshot; CSS computado e geometria são registrados para até 2000 elementos; screenshots muito longas passam a viewport, com indicação no relatório. Não testa menus e interações automaticamente. Para capturar um site público autorizado utilize o navegador nativo da IA quando disponível; se falhar, siga RA Visual Research. Arquivos externos ao HTML não serão carregados pelo renderizador local. Não confunda captura local com acesso ao site real.

## Interpretação de resultados
- RGB exato e tolerância por canal permanecem no report.json. Pixelmatch fornece métrica YIQ distinta, não a mesma tolerância RGB. SSIM é um índice estrutural, não uma porcentagem de fidelidade; não arredonde ou combine as métricas como se fossem equivalentes.
- Vision gera paleta de uma amostra reduzida e candidatos de contorno, não identificação semântica de componentes ou DOM.
- Motion gera frames por amostragem; não determina parâmetros CSS ou tempo exato de animação.
- Importar relatório Lighthouse não significa executá-lo; Axe requer bundle revisado. A IA pode fazer inspeções manuais/estáticas alternativas, rotuladas como tal.
- Em caso de ferramenta indisponível ou incompatível, mantenha o resultado básico possível, anote NOT_RUN e use a capacidade nativa ou o protocolo alternativo. Não declare sucesso em etapas que não executou.
