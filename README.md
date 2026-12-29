# papIAr

Skills de conversa para agentes de voz e texto, em bom português.

A base é design conversacional e UX, que mudam devagar. O que depende de uma ferramenta específica fica separado sempre que possível, porque envelhece rápido.

## Instalar no Claude Code

    /plugin marketplace add nathaliafranca/papiar
    /plugin install papiar@papiar

Depois, chame pelo nome, por exemplo `/papiar:auditar-prompt`. Cada skill é uma pasta com um `SKILL.md`, no [formato aberto Agent Skills](https://agentskills.io/).

## Skills

| Skill | Para que serve |
|---|---|
| `estruturar-prompt` | Montar o prompt em parte comum e etapas, com saída para cada situação |
| `auditar-prompt` | Achar no prompt o que quebra a conversa, engana ou atrapalha |
| `falar-em-portugues` | Fazer a voz ler certo valores, datas, telefones, siglas e e-mails |
| `tom-e-pontuacao` | Controlar tom, pausas e ênfase na ElevenLabs e na Retell |
| `ritmo-e-turno` | Tratar silêncio, interrupção, espera e falha de sistema na ligação |
| `entender-e-adaptar` | Entender gírias e regionalismos e adaptar a resposta à pessoa |
| `arquitetura-multiagente` | Decidir entre um agente ou vários e passar o contexto entre eles |
| `marcar-e-rotear` | Planejar as marcações de analytics e o roteamento do fluxo |
| `testar-agentes` | Criar casos de teste e automatizar a avaliação das conversas |

## Em que pé está

Versão inicial. As regras de pronúncia e de tom ainda não foram testadas ouvindo uma voz sintética, e as skills não foram validadas com um bot em conversa. Os exemplos usam a Brisa Fibra, empresa fictícia.

## Licença

[MIT](LICENSE).
