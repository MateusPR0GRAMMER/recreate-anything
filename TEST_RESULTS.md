# Validação executada — versão 0.1.0

Ambiente desta entrega: Python com Pillow 12.3.0. Comando: `python -m unittest discover -s tests -v`.

8 testes passaram: imagens idênticas, pixel alterado e erro médio, tolerância inclusiva, transparência, rejeição de dimensões distintas, recusa de diretório existente, tolerância inválida e rejeição de entrada animada. A execução de exemplo do CLI também gerou comparação, sobreposição, diff e relatório JSON.

Não executados: captura em navegador, inspeção DOM, reconstrução de um site, integração com clientes de IA, refinamento autônomo, MCP, testes entre sistemas operacionais e teste de carga máxima. O ambiente tinha o pacote Playwright, mas não o executável Chromium disponível. Nenhum motor de captura é distribuído nesta versão. Não há comprovação de inicialização automática por ZIP em qualquer cliente de IA.

A validação não representa garantia de ausência de bugs, segurança integral ou compatibilidade universal.

## Validação adicional — 0.2.0

Ambiente local de teste: Python 3.13.5, Pillow 12.3.0, NumPy 2.3.5, OpenCV 4.13.0.92, scikit-image 0.26.0, Playwright 1.57.0 e Chromium 144.0.7559.96. FFmpeg estava disponível no PATH. Não foram instaladas dependências nem compilados os grandes ZIPs.

`python -m unittest discover -s tests -v`: 16 testes passaram (8 antigos e 8 novos). Os novos verificaram diagnóstico, diff Pixelmatch e preservação RGB, igualdade, limite de tolerância, paleta/bordas, rejeição de vídeo inválido e importação/rejeição de relatório Lighthouse.

Testes adicionais com material sintético: Pixelmatch mediu 441 pixels diferentes de 4800 (90,8125% de correspondência com tolerância YIQ 0,1, AA excluído); SSIM mediu 0,8312923276613713; OpenCV encontrou o contorno esperado; FFmpeg extraiu quatro frames de vídeo de 2 s; Playwright renderizou e inspecionou HTML autocontido nas quatro resoluções, dimensões dos PNGs e largura de elemento verificadas, sem overflow. O teste do navegador usou --isolated-runtime em contêiner, não demonstra compatibilidade do sandbox em outros ambientes. O teste de Lighthouse usou JSON sintético, sem auditoria real.

NOT_RUN: execução de Axe Core, auditoria Lighthouse real, captura de URL externa com RA Browser (não suportada), interação automática de menus, teste de ausência absoluta de rede, auditoria integral de segurança, integração real com todos os clientes de IA, benchmark máximo e execução automática após simples upload. Nenhuma métrica sintética garante semelhança de sites reais.
