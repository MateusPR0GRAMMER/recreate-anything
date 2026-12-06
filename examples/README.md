# Exemplo reproduzível RA Diff

As duas imagens são desenhos geométricos fictícios criados para demonstrar o comparador; não representam sites existentes nem uma reconstrução realizada por IA. O segundo desenho possui uma pequena alteração intencional de posição e cor.

Para reproduzir em um novo diretório de saída:

```sh
python tools/ra_diff.py examples/reference.png examples/reconstruction.png --threshold 8 --output demo-result
```

Os arquivos incluídos em `examples/result/` foram gerados pelo script desta versão. Não use o percentual de teste como promessa de fidelidade de outros projetos.
