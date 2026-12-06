# RA Diff

Compara duas imagens estáticas PNG, JPEG ou WebP, com dimensões iguais após orientação EXIF, no máximo 16 milhões de pixels cada. Não acessa a rede nem altera entradas. Transparência é composta sobre branco. Não normaliza perfis de cor, não redimensiona, não registra alinhamento, não calcula SSIM e não exclui regiões.

`--threshold` é a diferença máxima por canal RGB tolerada (0–255, padrão 8). Um pixel corresponde quando **todos** os canais respeitam o limite. Métricas:
- `exact_match_percent`: proporção de pixels com três canais idênticos × 100;
- `threshold_match_percent`: proporção de pixels dentro da tolerância × 100;
- `mean_absolute_error_rgb_0_255`: média do erro absoluto por canal, entre 0 e 255.

`diff.png`: magnitude máxima por canal, realçada em vermelho; preto = idêntico. O realce não é a métrica. `overlay.png`: mistura 50/50. `comparison.png`: lado a lado, referência à esquerda. `report.json`: metodologia, dimensões e valores. Uma igualdade de pixels não mede segurança, funcionalidade ou similaridade semântica. Imagens diferentes podem obter 100% com tolerância 255; registre sempre o limite e a igualdade exata.

Use somente imagens cuja análise e reprodução em relatório sejam permitidas. Os resultados podem conter imagens da referência; não publique sem autorização.
