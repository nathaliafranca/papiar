# Modelo de prompt

Títulos em markdown ou tags XML servem. Mantenha a mesma ordem em todos os prompts e apague o que não usar.

## Parte comum

```
<papel>Quem é o agente, de qual empresa e em que canal fala.</papel>
<tom>Como fala. Uma ou duas frases.</tom>
<limites>O que não faz e o que faz no lugar.</limites>
```

## Uma etapa

```
<objetivo>O resultado que esta etapa precisa produzir.</objetivo>
<contexto>O que já se sabe sobre a pessoa e o que já aconteceu.</contexto>
<conducao>Como chegar ao resultado, incluindo os casos que exigem critério.</conducao>
<saidas>Quando termina, para onde vai e o que fazer se não der certo.</saidas>
```

## Exemplo

Brisa Fibra, empresa fictícia.

```
<objetivo>Confirmar quem está falando antes de tratar de fatura.</objetivo>
<contexto>A pessoa pediu a segunda via. Ainda não foi identificada.</contexto>
<conducao>Peça o CPF e a data de nascimento e diga para que servem. Se ela perguntar o valor antes, explique que precisa confirmar os dados primeiro.</conducao>
<saidas>Os dois conferem: siga para a fatura. Duas tentativas sem confirmar, ou recusa: transfira para o atendimento.</saidas>
```

## Ferramenta

A descrição da ferramenta responde: quando chamar, o que precisa ter em mãos e o que cada retorno significa, inclusive o de erro. Parâmetro com poucos valores possíveis recebe lista fechada.

```
identificar_cliente(cpf, data_nascimento)
Confere se os dois dados são da mesma pessoa. Chame quando tiver os dois.
Retorna o nome (conferem), "não confere" (peça para revisar) ou erro (a consulta falhou; não diga que o dado está errado).
```
