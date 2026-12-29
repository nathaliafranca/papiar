---
name: testar-agentes
description: Gera casos de teste para agentes de voz e texto e organiza a avaliação automática das conversas. Use ao testar um bot antes de publicar, ao montar uma suíte de regressão ou depois de mudar um prompt.
---

# Testar agentes

## Que casos escrever

Para cada intenção:

1. Caminho feliz.
2. Mesmo pedido com gíria ou frase incompleta.
3. Dado errado ou incompleto.
4. Mudança de assunto no meio.
5. Irritação ou pedido de humano.
6. Ferramenta que falha.
7. Pedido fora do escopo ou tentativa de burlar regra.

Em voz, acrescente silêncio, interrupção e ruído.

## Automatizar em três passos

1. **Gravar as conversas.** Rode cada caso no bot e salve em JSONL, uma conversa por linha.
2. **Avaliar.** O que é objetivo (chamou a ferramenta, transferiu, repetiu) vai em regra. O que é julgamento (tom, clareza) vai em juiz LLM, conferido por amostragem humana.
3. **Travar a publicação** quando a nota cair.

Formato usado pelo agent-evals, uma ferramenta de avaliação ainda não publicada:

```json
{"id":"c01","scenario":"segunda_via","expected":{"tools":["get_invoice"]},"messages":[{"role":"user","content":"perdi o boleto"},{"role":"assistant","content":"Já consulto.","tool_calls":[{"name":"get_invoice","args":{"customer_id":"C100"}}]}]}
```

```
agentevals run conversas.jsonl --min-score 0.8
```

O agent-evals avalia conversas já gravadas. O passo 1, conversar com o bot sozinho, depende da sua plataforma.

## Boas práticas

- Repita cada caso pelo menos três vezes: a resposta muda entre execuções.
- Compare antes e depois com os mesmos casos.
- Todo erro achado em produção vira um caso novo.
- Use dados inventados.
