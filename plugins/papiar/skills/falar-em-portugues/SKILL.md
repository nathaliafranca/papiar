---
name: falar-em-portugues
description: Escreve e revisa falas de agentes de voz em português do Brasil para que o TTS leia corretamente valores, datas, horas, telefones, documentos, protocolos, siglas, e-mails e endereços. Use ao criar ou revisar o prompt de um agente de voz em pt-BR, ou quando a voz sintética estiver lendo algo errado.
---

# Falar em português

O TTS lê o que recebe. Se o texto chega como "R$ 1.250,90", "03/04" ou "Av.", quem decide a leitura é o provedor, e ela pode mudar de uma voz para outra. Escreva a fala do jeito que ela deve soar.

Estas regras são um ponto de partida. Vozes e provedores se comportam de formas diferentes, então teste com as frases de [testes.md](testes.md).

## Como usar esta skill

- **Criar um agente:** cole o bloco "Para colar no prompt" no prompt de sistema e ajuste ao seu caso.
- **Revisar um prompt ou uma fala:** aponte cada trecho que o TTS pode ler errado, mostre como está, como deveria ficar e por quê. Revise também os exemplos dentro do prompt, porque o modelo tende a copiar o formato deles.
- **Dúvida sobre uma voz específica:** não presuma o comportamento. Peça um teste de escuta.

## Regras

### Dinheiro

| Escrito | Fala |
|---|---|
| R$ 1.250,90 | mil duzentos e cinquenta reais e noventa centavos |
| R$ 1.200,00 | mil e duzentos reais |
| R$ 99,90 | noventa e nove reais e noventa centavos |
| R$ 1,00 | um real |
| R$ 0,50 | cinquenta centavos |

- Não diga "vírgula" nem "zero centavos".
- Depois de "mil", use "e" quando o resto for menor que cem ou centena cheia: "mil e cinquenta", "mil e duzentos", mas "mil duzentos e cinquenta".

### Datas e horas

| Escrito | Fala |
|---|---|
| 03/04 | três de abril |
| 01/05 | primeiro de maio |
| 14h30 | duas e meia da tarde |
| 12h00 | meio-dia |
| 02h00 | duas da manhã |

- O ano só entra quando houver chance de confusão.
- Junte o dia da semana quando ajudar: "sexta-feira, dia dez".
- Horas concordam no feminino: "uma hora", "duas horas".

### Telefone, CPF, CEP e protocolo

Fale dígito por dígito, em grupos curtos. A vírgula marca a pausa.

| Escrito | Fala |
|---|---|
| (11) 98765-4321 | onze, nove oito sete, seis cinco, quatro três dois um |
| 123.456.789-09 | um dois três, quatro cinco seis, sete oito nove, final zero nove |
| 01310-100 | zero um três um zero, um zero zero |
| AB-4072 | A, B, quatro zero sete dois |

- "Meia" no lugar de "seis" é comum ao ditar, mas "meia" também quer dizer metade. Escolha um padrão e use sempre o mesmo.
- Ao ouvir a pessoa, aceite "meia" como seis.
- Em dado sensível, confirme só o final: "o CPF com final zero nove, certo?".
- Depois de um número longo, pergunte se quer que repita.

### E-mail, site e siglas

| Escrito | Fala |
|---|---|
| ana.souza@exemplo.com.br | ana, ponto, souza, arroba, exemplo, ponto com, ponto bê erre |
| www.exemplo.com | dáblio dáblio dáblio, ponto, exemplo, ponto com |
| @brisafibra | arroba brisa fibra |
| exemplo.com/ajuda | exemplo ponto com, barra, ajuda |
| nome_sobrenome | nome, underline, sobrenome |

- O "www" quase sempre pode ser omitido: "exemplo ponto com" basta.
- No prompt, escreva "arroba", "ponto", "barra", "traço" e "underline" em vez do símbolo.
| CPF | cê pê efe |
| PIX | pix |

- Sigla que se lê como palavra fica como palavra (PIX, Procon). Sigla soletrada pode precisar ser escrita por extenso.
- Evite ditar endereços longos. Ofereça enviar por mensagem.

### Abreviações, unidades e ordinais

| Escrito | Fala |
|---|---|
| Av., R., nº, apto. | avenida, rua, número, apartamento |
| 500 Mbps | quinhentos megas |
| 15% | quinze por cento |
| 2ª via | segunda via |
| 2 faturas | duas faturas |

- Atenção à concordância: "um" ou "uma", "dois" ou "duas".

### Escrita fonética

Quando a voz erra uma palavra, escreva como ela soa. É comum com estrangeirismo, nome próprio e marca.

| Palavra | Tente |
|---|---|
| Wi-Fi | uai-fai |
| login | lóguin |
| site | sáiti |
| online | on-láine |
| QR Code | quiu-ar côude |

- Teste a grafia normal primeiro. Muitas vozes já leem certo, e a reescrita pode piorar.
- Use só no texto que vai para o TTS. Na tela, no registro e na mensagem escrita, mantenha a grafia correta.
- Dicionário de pronúncia só vale se o modelo da voz aplicar. A [Retell avisa](https://docs.retellai.com/build/add-pronunciation) que a maioria dos agentes fora do inglês usa o `eleven_flash_v2_5`, que ignora as entradas. Confira o modelo antes de contar com isso.

### Jeito falado

Frase escrita para ler soa dura quando é falada.

| Escrito | Falado |
|---|---|
| Informamos que sua solicitação foi registrada. | Pronto, já registrei seu pedido. |
| Para prosseguirmos, necessito do seu CPF. | Pra continuar, me fala seu CPF? |
| Deseja que eu efetue o envio? | Quer que eu envie? |

- "Pra" e "tá" dependem da personalidade do agente. Decida o registro e mantenha.
- Não force gíria nem imite sotaque pela grafia.

### Formatação

Nada de markdown, emoji, lista numerada, parênteses ou barra na fala. Troque "o(a)" e "e/ou" por uma frase que soe natural.

## Para colar no prompt

```
Tudo o que você escrever será lido em voz alta, em português do Brasil.

- Escreva valores, datas e horas como se fala: "noventa e nove reais e noventa centavos", "três de abril", "duas e meia da tarde".
- Fale telefone, CPF, CEP e protocolo dígito por dígito, em grupos curtos separados por vírgula.
- Escreva abreviações por extenso: avenida, número, apartamento.
- Não use markdown, emoji, lista, parênteses ou barra.
- Depois de dizer um número longo, pergunte se a pessoa quer que repita.
- Não altere nenhum dígito. Se um dado estiver incompleto ou ilegível, diga que não conseguiu confirmar.
```

## Antes e depois

Exemplo com a Brisa Fibra, uma provedora de internet fictícia.

**Antes**

> Sua fatura de R$ 129,90 venceu em 05/12. Protocolo: BF-20931. Acesse www.brisafibra.com.br/2via.

**Depois**

> Sua fatura de cento e vinte e nove reais e noventa centavos venceu no dia cinco de dezembro. Posso enviar a segunda via por mensagem?
>
> Se quiser anotar o protocolo, é B, F, dois zero nove três um.

Além de ajustar a leitura, a versão nova troca o endereço ditado por um envio e faz uma pergunta só.
