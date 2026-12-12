# skill-valuation-multiples

[English](README.md) | Português

Um plugin do Claude Code com uma skill, `valuation-multiples`.

Ensina o agente a calcular e interpretar os principais múltiplos de mercado (P/L, P/VP, dividend yield, EV/EBITDA) e comparar empresas, com um pequeno script calculador.

## O que o agente aprende

Depois desta skill o agente sabe calcular os quatro principais múltiplos de mercado de uma empresa listada (P/L, P/VP, dividend yield, EV/EBITDA) a partir dos números dela, ler cada um com seus limites, comparar empresas do mesmo setor e relatar critérios e cenários sem dizer o que comprar ou vender.

O método tem cinco etapas: reunir os dados com fonte e data, calcular os múltiplos (um calculador incluso, só biblioteca padrão), ler cada múltiplo, comparar dentro de um setor e relatar com contexto. A fonte de dados é escolhida na hora.

## Requisitos

- [Claude Code](https://docs.claude.com/en/docs/claude-code) ou Claude Cowork (o app desktop do Claude)

## Instalação

**Opção A: dentro do Claude Code** (digite na caixa de conversa):

```
/plugin marketplace add lukeware-hub/skill-valuation-multiples
/plugin install skill-valuation-multiples@skill-valuation-multiples
```

**Opção B: pelo terminal:**

```
claude plugin marketplace add lukeware-hub/skill-valuation-multiples
claude plugin install skill-valuation-multiples@skill-valuation-multiples
```

**Opção C: peça ao Claude.** Diga: "instale o plugin skill-valuation-multiples do marketplace lukeware-hub/skill-valuation-multiples".
O Claude roda os comandos da opção B.

**Opção D: app desktop do Claude / Cowork.** Nas configurações de plugins do app, adicione o marketplace `lukeware-hub/skill-valuation-multiples` e instale `skill-valuation-multiples`, ou peça ao Claude lá: "instale o plugin skill-valuation-multiples do marketplace lukeware-hub/skill-valuation-multiples". O caminho exato do menu pode mudar entre versões do app; se não achar, peça ao Claude.

Depois **abra uma nova sessão do Claude Code** (ou reinicie o app) para a skill carregar. Confira com
`claude plugin list`: deve aparecer `skill-valuation-multiples@skill-valuation-multiples`, status enabled.

## Como usar

Peça ao Claude Code com suas palavras; a skill é escolhida pela descrição. Na hora de rodar, ela lista o que cada
etapa precisa, detecta o que você já tem e pergunta qual tecnologia usar.

| Você pede | O que acontece |
| --- | --- |
| "Essa ação está cara? preço 40, lucro por ação 2,67, dividendos 2" | O agente calcula P/L e dividend yield, lê com os limites e pede o que falta (valor patrimonial, EBITDA, dívida líquida) |
| "Compare a empresa A e a B pelos múltiplos" | Tabela lado a lado, leitura de cada múltiplo e aviso de que a comparação só vale dentro de um setor |
| "O que significa um P/VP de 0,8?" | Explicação simples, com o caso oposto (barata, ou em dificuldade temporária) |

## Limites

- Só informação: não é recomendação de investimento, nem de compra ou venda pessoal. Em decisões de alto valor, fale com um profissional qualificado.
- Um múltiplo sozinho não é veredito; a skill não cobre análise fundamentalista completa, fluxo de caixa descontado nem visão macro.
- O calculador incluso não acessa a rede; buscar os dados depende da fonte que você escolher, e todo número deve ter fonte e data.

## Exemplos (podem estar desatualizados)

Veja [`references/examples.md`](skills/valuation-multiples/references/examples.md): as ferramentas, configurações, códigos e padrões de prompt conhecidos como exemplos e suas alternativas, cada um com um mês. São sugestões sem compromisso que a skill oferece na hora de rodar, nunca passos da skill.

## Atualizar e desinstalar

Atualizar (depois abra uma nova sessão):

```
claude plugin marketplace update skill-valuation-multiples
claude plugin update skill-valuation-multiples@skill-valuation-multiples
```

Desinstalar:

```
claude plugin uninstall skill-valuation-multiples@skill-valuation-multiples
claude plugin marketplace remove skill-valuation-multiples
```

## Licença

[MIT](LICENSE)
