# Validação executada — versão 0.1.0

Ambiente desta entrega: Python com Pillow 12.3.0. Comando: `python -m unittest discover -s tests -v`.

8 testes passaram: imagens idênticas, pixel alterado e erro médio, tolerância inclusiva, transparência, rejeição de dimensões distintas, recusa de diretório existente, tolerância inválida e rejeição de entrada animada. A execução de exemplo do CLI também gerou comparação, sobreposição, diff e relatório JSON.

Não executados: captura em navegador, inspeção DOM, reconstrução de um site, integração com clientes de IA, refinamento autônomo, MCP, testes entre sistemas operacionais e teste de carga máxima. O ambiente tinha o pacote Playwright, mas não o executável Chromium disponível. Nenhum motor de captura é distribuído nesta versão. Não há comprovação de inicialização automática por ZIP em qualquer cliente de IA.

A validação não representa garantia de ausência de bugs, segurança integral ou compatibilidade universal.
