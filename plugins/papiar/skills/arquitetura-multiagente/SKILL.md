---
name: arquitetura-multiagente
description: Ajuda a decidir entre um agente e vários e a desenhar orquestração, passagem de contexto e limites de cada agente. Use quando um prompt ficar grande demais ou o bot precisar cobrir assuntos diferentes.
---

# Arquitetura multiagente

## Antes de dividir

Comece com um agente. Divida quando houver sinal claro: instruções de assuntos diferentes brigando, ferramentas demais para um agente escolher bem, ou uma parte que precisa de regra, modelo ou permissão própria.

Cada agente a mais traz latência, custo e um ponto em que o contexto pode se perder.

## Formatos comuns

| Formato | Quando usar |
|---|---|
| Um agente com ferramentas | escopo pequeno |
| Roteador e especialistas | assuntos independentes (financeiro, suporte, vendas) |
| Sequência de etapas | processo com ordem fixa |

## Para cada agente, escreva

- O que faz e o que não faz.
- Quais ferramentas pode chamar.
- O que recebe e o que devolve.
- Quando devolve a conversa ou chama humano.

## Cuidados

- A pessoa não deve perceber a troca nem repetir o que já disse.
- Tom e regras comuns ficam em um lugar só.
- Ação sensível é validada no sistema, não só no prompt.
- Teste o roteador separado dos especialistas.
