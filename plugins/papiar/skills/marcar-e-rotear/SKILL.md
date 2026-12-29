---
name: marcar-e-rotear
description: Planeja o tagueamento (marcações de analytics) e o roteamento de um fluxo conversacional. Use ao desenhar ou revisar um fluxo, ou quando não der para saber onde as conversas estão falhando.
---

# Marcar e rotear

## Por que marcar

Sem marcação você sabe quantas conversas houve, mas não onde a pessoa desistiu, por que foi transferida ou se o problema foi resolvido.

## O que marcar

| Momento | Exemplo |
|---|---|
| Intenção identificada | `intencao.segunda_via` |
| Etapa alcançada | `segunda_via.identificado` |
| Resultado | `segunda_via.boleto_enviado` |
| Falha | `erro.ferramenta_fatura`, `nao_entendi` |
| Saída | `transferido.pedido_do_cliente`, `abandono` |

- Um padrão de nome só, documentado.
- Todo caminho termina em um resultado, inclusive os de erro.
- Nunca coloque dado pessoal na marcação.

## Roteamento

- Liste cada intenção, o destino e o que precisa ser coletado antes.
- Defina o que acontece quando há duas intenções na mesma frase e quando não há nenhuma.
- Limite as tentativas. Depois de duas sem entender, mude a abordagem ou passe para humano.
- Na transferência, envie o que já foi coletado.

## Revisar

Desenhe o fluxo e procure nó sem saída, laço sem limite, rota que ninguém alcança e fim sem marcação.
