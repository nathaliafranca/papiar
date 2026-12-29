---
name: tom-e-pontuacao
description: Controla tom, emoção, pausas e ênfase de agentes de voz na ElevenLabs e na Retell, com tags, pontuação e configurações. Use quando a voz soar robótica, apressada ou no tom errado, ou ao escrever um prompt de voz expressivo.
---

# Tom e pontuação

Conferido na documentação em dezembro de 2026. Ela muda rápido, e nenhuma das páginas lidas fala de português: teste tudo na voz escolhida.

## Emoção

**ElevenLabs** aceita tags entre colchetes, no meio do texto, nos modelos v3 e v4 ([guia](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices), [artigo](https://elevenlabs.io/blog/v3-audiotags)):

```
[excited] Consegui resolver aqui!
[sighs] Entendo, é chato mesmo.
```

Exemplos documentados: `[laughs]`, `[sighs]`, `[excited]`, `[curious]`, `[sarcastic]`, `[sorrowful]`, `[whispers]`, `[quietly]`, `[shouts]`.

**Retell** oferece tags como `[happy]` no Expressive Mode, com voz da plataforma. O tom geral se ajusta nas configurações do agente.

- Use pouca tag. Uma por fala costuma bastar.
- A voz precisa combinar: uma voz calma não vira animada só com a tag.
- Em cobrança, reclamação ou problema de saúde, não use humor nem animação.

## Pontuação

| Sinal | Efeito descrito |
|---|---|
| Vírgula | pausa curta, respiração |
| Reticências | pausa com peso ou hesitação |
| Traço com espaços ( - ) | pausa. Na Retell, sem os espaços não funciona |
| MAIÚSCULAS | ênfase (ElevenLabs) |
| Exclamação | mais emoção |
| Interrogação | entonação de pergunta |

## Pausas

- ElevenLabs: `<break time="1.5s" />`, até 3 segundos, **não funciona no v3 nem no v4**. Neles, use reticências, quebra de linha ou `[pause]`.
- Retell: traço com espaços.

## Soletrar

- Retell: `<spell>B7X4KQ9</spell>`. Só letras e números; com outro caractere, a tag é ignorada.
- ElevenLabs: a opção `text_normalisation_type` define quem escreve números por extenso, o modelo de linguagem (`system_prompt`, padrão) ou o normalizador da voz (`elevenlabs`).

## Testar

Grave a mesma frase de cinco jeitos e compare:

1. Pronto, resolvi seu problema.
2. Pronto! Resolvi seu problema!
3. Pronto... resolvi seu problema.
4. Pronto - resolvi seu problema.
5. [excited] Pronto, resolvi seu problema.

| # | Voz e modelo | O que mudou |
|---|---|---|
