---
name: auditar-prompt
description: Audita prompts de agentes de voz e texto em português e aponta o que pode quebrar a conversa, enganar a pessoa atendida ou atrapalhar. Use ao revisar um prompt antes de publicar ou quando o agente se comportar de forma inconsistente.
---

# Auditar prompt

A auditoria julga o prompt pelo que ele causa na conversa. Um apontamento sem consequência que você saiba descrever não entra no relatório.

## Passos

1. **Conheça o bot.** Use o [perfil](reference/perfil-do-bot.md) preenchido: canal, ferramentas, variáveis, limites e falsos positivos já aceitos. Sem perfil, pergunte o canal e o objetivo e diga no relatório o que não deu para conferir.
2. **Passe o script:** `python lint.py prompt.txt`. Ele acha erro mecânico (par sem fechar, espaço, palavra ou pontuação duplicada, linha quase igual) e sai com código 1 quando encontra algo. Teste com [exemplo-com-erros.txt](exemplo-com-erros.txt). Ele pula o que está entre cercas de código: rode sobre o arquivo só com o prompt, sem cercas.
3. **Leia o prompt inteiro** procurando o que o script não vê, com os [anti-padrões](reference/anti-padroes.md) ao lado.
4. **Percorra a conversa** no lugar da pessoa atendida: caminho feliz, dado errado, silêncio (em texto, quem age é o sistema: confira se há essa regra), recusa, ferramenta com erro e assunto fora do escopo. Cada ponto sem próximo passo é um apontamento.

Termina quando todo apontamento do script foi confirmado ou descartado e os seis caminhos foram percorridos.

## Gravidade

| Nível | Quando |
|---|---|
| Quebra | a conversa trava, a ferramenta recebe dado errado, a tag não fecha |
| Engana | o agente pode inventar, prometer o que não existe ou expor dado |
| Atrapalha | repete, confunde, pergunta o que já sabe, soa errado no canal |
| Estilo | o resto |

Um prompt só segue para teste sem nada em **Quebra** e **Engana**.

## Relatório

Do mais grave ao menos grave, um bloco por problema: linha, trecho atual, o que pode acontecer na conversa e sugestão. Separe o que você viu no texto do que só um teste confirma.

Aponte e sugira. Reescrever o prompt inteiro, só se pedirem.

## Falso positivo

Antes de apontar, veja se é intencional: regra de segurança repetida em prompts que rodam separados, grafia feita para a voz, frase fixa exigida por lei ou pelo cliente, informalidade que é da persona. Quando a pessoa disser que é de propósito, anote no perfil, com o motivo, para não voltar na próxima auditoria.
