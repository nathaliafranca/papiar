---
name: estruturar-prompt
description: Organiza o prompt de um agente de voz ou texto em parte comum e etapas, com objetivo, critério e saída para cada situação. Use ao criar um prompt do zero ou quando um prompt longo ficar difícil de manter.
---

# Estruturar prompt

Um bom prompt dá ao modelo o objetivo, o contexto e o critério para decidir. Regra fixa fica para o que não pode variar: segurança, dinheiro, lei.

## Passos

1. **Conheça o bot.** Preencha o [perfil](../auditar-prompt/reference/perfil-do-bot.md): canal, ferramentas, variáveis e limites. O que ninguém informou fica como "a confirmar", sem inventar.
2. **Desenhe a conversa antes de escrever:** as fases, o que precisa estar coletado para entrar em cada uma e o que faz sair.
3. **Separe o comum do que é de etapa.** Persona, tom, canal e limites aparecem uma vez só. Cada etapa leva apenas as instruções e ferramentas de que precisa. Conversa curta, sem fases, fica em um prompt só.
4. **Escreva** com o [modelo](reference/modelo-de-prompt.md).
5. **Tire do modelo o que o sistema já sabe.** Se o código decide o caso, monte o prompt só com o trecho que vale ([como fazer](reference/condicionais-e-variaveis.md)).
6. **Audite** com a [auditar-prompt](../auditar-prompt/SKILL.md).

Termina quando toda etapa tem entrada e saída, todo dado citado tem de onde vir e toda ferramenta tem o que fazer quando dá erro.

## O que entregar

- O prompt, em um arquivo só dele. Parte comum primeiro; depois as etapas, escolhidas por condição quando o sistema remonta o prompt, ou em sequência quando não remonta.
- A descrição de cada ferramenta.
- O perfil preenchido e o que ficou a confirmar.

Se uma consulta muda a etapa no meio do turno, confirme que o sistema remonta o prompt antes da resposta. Se não remonta, as duas etapas vão juntas.

## Critérios

- **Intenção em vez de frase pronta.** Frase fixa só quando lei, cliente ou voz exigirem.
- **Uma informação, um lugar.** Quando usar uma ferramenta se explica na descrição dela, não de novo no prompt.
- **Toda situação tem saída:** dado inválido, silêncio, recusa, erro, assunto de fora. Em texto o modelo não age sem mensagem nova, então o silêncio é regra do sistema: tempo, mensagem e encerramento.
- **Ação sem volta pede confirmação** antes.
- **Cada linha muda algum comportamento.** Na dúvida, teste com e sem ela.
