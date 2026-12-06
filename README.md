# MELHOR FUNCIONAMENTO EM CHATGPT

# Recreate Anything (RA) — Advanced Visual Engine 0.2.0

Pacote portátil de engenharia visual para reconstrução autorizada de interfaces. Projetado para ser enviado como ZIP a uma IA capaz de ler arquivos, junto de uma referência e de uma tarefa.

**Comece em [START_HERE.md](START_HERE.md).** O núcleo é [core/MASTER_PROMPT.md](core/MASTER_PROMPT.md), baseado no prompt de 16 seções. O protocolo separa análise, construção, validação e entrega e exige evidências reais.

## Uso com IA
Anexe o ZIP e uma referência autorizada (ou forneça uma URL permitida). Envie a mensagem: `Use o Recreate Anything para recriar a referência anexada.` Se necessário, indique o escopo e confirme as permissões de reprodução. Não é preciso instalar este pacote no seu computador quando a IA dispõe das ferramentas adequadas. O funcionamento depende da capacidade do cliente de ler ZIPs e de gerar arquivos; não há inicialização automática garantida nem acesso adicional a ferramentas.

## RA Visual Research — alternativa à captura direta
Se a IA não conseguir abrir o site ou capturar toda a referência, deve realizar uma pesquisa visual aprofundada com as ferramentas de pesquisa disponíveis e permitidas antes de solicitar prints. O [protocolo](protocol/VISUAL_RESEARCH.md) define fontes, verificações, classificação das evidências e limites legais. Não é um motor de busca executável nem um meio de contornar restrições de acesso.

## Novidades — Advanced Visual Engine 0.2.0
- RA Doctor: detecta importações e executáveis presentes no ambiente.
- RA Diff avançado: incorpora Pixelmatch com licença ISC, preserva o comparador RGB original e acrescenta SSIM opcional.
- RA Vision: paleta, bordas e contornos com OpenCV opcional.
- RA Browser: captura e inspeção de HTML local autocontido em quatro resoluções, com adaptador Axe opcional.
- RA Motion: extração de frames com FFmpeg disponível.
- RA Performance: importação de relatórios Lighthouse; auditoria própria não incluída.

[Manual de integrações](integrations/README.md) · [Roteamento de ferramentas](protocol/TOOL_ROUTING.md) · [Resultados reais de testes](TEST_RESULTS.md).

Para utilizar, envie o ZIP e a referência à IA. Não há servidor, chave API, MCP ou instalação obrigatória no seu PC. A capacidade executável depende do ambiente da IA; a modalidade Portable preserva o protocolo quando não houver execução de código. Não existe garantia de inicialização automática apenas com upload.

## Ferramenta real incluída: RA Diff
Python 3.10+ e Pillow. Sem rede ou chaves de API durante a execução. Em ambiente adequado, após revisar o código e autorizar a instalação caso necessário:

```sh
python -m pip install -r requirements.txt
python tools/ra_diff.py referencia.png recriacao.png --output resultados --threshold 8
python -m unittest discover -s tests -v
```

O diretório `resultados` deve ser novo. O script exige imagens de tamanho igual; não redimensiona, não alinha e não mascara diferenças automaticamente. Produz `comparison.png`, `overlay.png`, `diff.png`, `report.json`. As imagens são convertidas para RGB sobre fundo branco após correção de orientação EXIF. A diferença é definida por valores RGB de 8 bits; não se trata de uma métrica perceptual ou de uma garantia de fidelidade semântica. Consulte `tools/README.md`.

## Base preservada da versão 0.1.0
- Protocolo de inicialização, prompt mestre, política de segurança e fluxo de trabalho.
- Manifesto de capacidades, modelos de projeto, sessão e relatório.
- Motor RA Diff local com testes automatizados e exemplo fictício reproduzível.
- Na versão 0.1.0, captura, análise DOM, visão, reconstrução, movimento e correção eram apenas protocolos; os novos adaptadores parciais estão descritos acima e no manifesto.

Não inclui servidor MCP, modelo de IA, backend, credenciais, navegador empacotado, dependências binárias ou integração automática com provedores. Não garante 98% de similaridade. A comparação do exemplo demonstra apenas a ferramenta de diferenças, não uma reconstrução real de website.

O pacote não estabelece uma licença para conteúdo de terceiros. O repositório permanece privado; a escolha de licença do projeto cabe ao proprietário.
