# Condicionais e variáveis

A sintaxe muda conforme o sistema que monta o prompt. O exemplo usa [Jinja](https://jinja.palletsprojects.com/).

```
{% if fatura_vencida %}
Avise que a fatura de {{ valor }} venceu e ofereça a segunda via.
{% else %}
Informe que a fatura de {{ valor }} vence em {{ data }}.
{% endif %}
```

O modelo recebe só o trecho que vale: menos texto e menos chance de escolher o caminho errado.

- Toda variável existe antes de ser usada, e há o que fazer se vier vazia.
- Confira o tipo: o texto `"false"` conta como verdadeiro em uma condição.
- Teste o prompt já montado em cada combinação.
