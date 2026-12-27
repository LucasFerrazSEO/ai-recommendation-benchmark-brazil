[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# Benchmark de recomendação por IA no Brasil

[![Dados: CC BY 4.0](https://img.shields.io/badge/Dados-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25694111.svg)](https://doi.org/10.5281/zenodo.25694111) [![validate](https://github.com/LucasFerrazSEO/ai-recommendation-benchmark-brazil/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/ai-recommendation-benchmark-brazil/actions/workflows/validate.yml)

Dados abertos sobre **o que os assistentes de IA respondem quando alguém no Brasil pergunta qual empresa contratar**. Cada edição cobre um segmento em uma data, no ChatGPT, Claude, Gemini, Perplexity e Google AI Mode, e todas usam as mesmas colunas.

Os dados mostram quantas respostas nomearam uma empresa, quantas empresas diferentes apareceram, quanto as menções se concentraram e que tipos de fonte foram citados. Nenhuma empresa ou pessoa é nomeada.

Criado e mantido por Lucas Ferraz, especialista em SEO e Generative Engine Optimization no Brasil, com dados sob CC BY 4.0 e código sob a licença MIT. Para citar, use o DOI [10.5281/zenodo.25694111](https://doi.org/10.5281/zenodo.25694111), que sempre leva à versão mais recente, ou **Cite this repository** no GitHub (`CITATION.cff`).

![59 de 160 corretoras de seguros foram nomeadas uma vez só em 91 respostas válidas](assets/mentions.pt-BR.svg)

## Sumário

- [Resultados por edição](#resultados-por-edição)
- [Como ler os números](#como-ler-os-números)
- [Resumo](#resumo)
- [Arquivos](#arquivos)
- [Como as respostas foram medidas](#como-as-respostas-foram-medidas)
- [O que pode ser comparado](#o-que-pode-ser-comparado)
- [Limitações](#limitações)
- [Como repetir a medição](#como-repetir-a-medição)
- [Próximas edições](#próximas-edições)
- [Como contribuir](#como-contribuir)
- [Repositórios relacionados](#repositórios-relacionados)

## Resultados por edição

<!-- summary:start -->
| Segmento | Data | Canal | Respostas válidas | Respostas que nomeiam empresa | Empresas distintas | Menções | Empresas que somam metade das menções |
|---|---|---|---|---|---|---|---|
| [Escritórios de advocacia (piloto)](editions/2026-09-21-law-firms/edition.json) | 2026-09-21 | navegador | 5 de 5 | 5 de 5 | 24 | 29 | n/d |
| [Agências de GEO](editions/2026-10-01-geo-agencies/edition.json) | 2026-10-01 | navegador | 28 de 30 | 28 de 28 | 41 | 156 | 6 |
| [Corretores de seguros](editions/2026-10-05-insurance-brokers/edition.json) | 2026-10-05 | navegador | 91 de 100 | 87 de 91 | 160 | 470 | 29 |
| [Criação de sites](editions/2026-11-13-website-creation/edition.json) | 2026-11-13 | API | 48 de 48 | 44 de 48 | 89 | 201 | 22 |
<!-- summary:end -->

As edições não foram medidas da mesma forma, então a tabela é um índice, e não um ranking de segmentos. O piloto de advocacia teve uma rodada por superfície.

## Como ler os números

- Em 05/10/2026, 87 das 91 respostas válidas nomearam ao menos uma corretora de seguros, e apareceram 160 corretoras diferentes. A mais nomeada recebeu 26 das 470 menções;
- em 01/10/2026, as 28 respostas válidas sobre agências de GEO nomearam 41 agências, e 6 delas somaram metade das 156 menções;
- em 13/11/2026, 44 das 48 respostas nomearam alguém para criar o site. As 4 respostas sem nome vieram do Claude, em 12 rodadas.

Essas frases descrevem aquelas respostas naquelas datas. Elas não explicam por que uma empresa foi nomeada nem preveem a próxima resposta.

<!-- surfaces:start -->
### Agências de GEO, 2026-10-01

| Superfície | Respostas válidas | Respostas que nomeiam empresa | Empresas distintas | Empresas por resposta | Empresa mais nomeada, parte das menções |
|---|---|---|---|---|---|
| ChatGPT | 6 de 6 | 6 de 6 | 7 | 4,7 | 21,4% (6 de 28) |
| Claude | 6 de 6 | 6 de 6 | 16 | 6,3 | 15,8% (6 de 38) |
| Gemini | 4 de 6 | 4 de 4 | 15 | 6,3 | 16,0% (4 de 25) |
| Google AI Mode | 6 de 6 | 6 de 6 | 17 | 5,5 | 12,1% (4 de 33) |
| Perplexity | 6 de 6 | 6 de 6 | 16 | 5,3 | 15,6% (5 de 32) |

### Corretores de seguros, 2026-10-05

| Superfície | Respostas válidas | Respostas que nomeiam empresa | Empresas distintas | Empresas por resposta | Empresa mais nomeada, parte das menções |
|---|---|---|---|---|---|
| ChatGPT | 20 de 20 | 18 de 20 | 45 | 4,8 | 7,4% (7 de 95) |
| Claude | 20 de 20 | 18 de 20 | 49 | 4,4 | 4,6% (4 de 87) |
| Gemini | 11 de 20 | 11 de 11 | 41 | 6,8 | 10,7% (8 de 75) |
| Google AI Mode | 20 de 20 | 20 de 20 | 55 | 5,1 | 10,8% (11 de 102) |
| Perplexity | 20 de 20 | 20 de 20 | 51 | 5,6 | 7,2% (8 de 111) |

### Criação de sites, 2026-11-13

| Superfície | Respostas válidas | Respostas que nomeiam empresa | Empresas distintas | Empresas por resposta | Empresa mais nomeada, parte das menções |
|---|---|---|---|---|---|
| ChatGPT | 12 de 12 | 12 de 12 | 17 | 2,5 | 10,0% (3 de 30) |
| Claude | 12 de 12 | 8 de 12 | 43 | 5,3 | 4,7% (3 de 64) |
| Gemini | 12 de 12 | 12 de 12 | 38 | 5,8 | 5,8% (4 de 69) |
| Perplexity | 12 de 12 | 12 de 12 | 23 | 3,2 | 7,9% (3 de 38) |
<!-- surfaces:end -->

Uma participação calculada sobre poucas respostas muda bastante com uma rodada a mais. Leia o percentual junto com a contagem entre parênteses.

## Resumo

| | |
|---|---|
| O que é | Conjunto de dados sobre recomendações de IA no Brasil, por segmento e data, em um formato único |
| Para quem é | Pesquisadores, jornalistas, profissionais de SEO e GEO e empresas que procuram uma referência com contagem e data |
| Que problema resolve | Estudos de recomendação por IA com colunas diferentes, sem o número de rodadas ou sem o Brasil |
| O que inclui | 4 edições, 183 rodadas, 172 respostas válidas, CSV e JSON, dicionário, JSON Schema, validador e testes |
| Requisitos | Nenhum para usar os dados. Python 3.9 ou mais recente para os scripts, sem outros pacotes |
| Idiomas | Perguntas feitas em português do Brasil. Documentação em inglês, português e espanhol |
| Limitações | Poucas rodadas por edição e amostra que não representa o país. Veja [Limitações](#limitações) |
| Licença | Dados CC BY 4.0, código MIT |
| Autor | Lucas Ferraz |

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [`data/benchmark.csv`](data/benchmark.csv) | Todas as edições, com uma linha do total, uma por superfície e uma por cidade |
| [`data/benchmark.json`](data/benchmark.json) | As mesmas linhas, mais as perguntas, as superfícies e as limitações de cada edição |
| [`data/dictionary.csv`](data/dictionary.csv) | Significado de cada coluna e do campo vazio, em inglês |
| [`editions/`](editions) | Contagens brutas e método de cada edição |
| [`schema/edition.schema.json`](schema/edition.schema.json) | JSON Schema do `edition.json` |
| [`docs/verification.md`](docs/verification.md) | Como cada número foi conferido contra a origem, em inglês |
| [`checksums.sha256`](checksums.sha256) | SHA-256 dos arquivos de dados |

Para ler só o total de cada edição com Python:

```python
import csv

with open("data/benchmark.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        if row["breakdown"] == "edition":
            print(row["segment"], row["date_end"], row["runs_valid"], row["distinct_companies"])
```

Campo vazio quer dizer que o dado não foi medido. Nunca quer dizer zero.

## Como as respostas foram medidas

1. Perguntas fixas, na voz de um cliente e sem nenhuma marca, são feitas em conversa nova a cada rodada;
2. um texto fixo pede ao assistente que ignore memória e personalização, exceto no Google AI Mode;
3. uma empresa conta uma vez por resposta, quando a resposta a oferece como opção de contratação. Na edição de criação de sites, não contam marketplaces, construtores de site e nomes citados só como fonte. Na edição de seguros, corretoras digitais contam;
4. recusas e respostas incompletas saem do denominador e ficam em `runs_invalid`;
5. os tipos de fonte vêm dos domínios registrados em cada resposta, com a lista pública do [estudo sobre as fontes que as IAs citam](https://github.com/LucasFerrazSEO/seo-geo-studies/blob/main/studies/2026-11-sources-ai-cites/README.pt-BR.md).

As perguntas exatas, o canal, o modelo quando conhecido e a sessão de cada superfície estão no `edition.json`.

## O que pode ser comparado

A coluna `comparability_group` é montada com canal, superfícies, modelos, rodadas, tipo de pergunta, lugares e regra de contagem. **Duas edições só podem ser comparadas quando o grupo é o mesmo.** Nenhum par das edições atuais cumpre essa regra.

Dentro de uma edição, as superfícies podem ser lidas lado a lado quando `comparable_within_edition` é `yes`. No piloto de advocacia o valor é `no`, porque as superfícies receberam perguntas diferentes.

## Limitações

- **Poucas rodadas.** A maior edição tem 100, e algumas superfícies têm menos de 12 respostas válidas;
- **as respostas variam.** A mesma pergunta pode trazer outras empresas minutos depois;
- **a amostra não é representativa.** Perguntas, cidades e segmentos foram escolhidos pelo autor, e nada aqui descreve o Brasil inteiro;
- **um dia por edição.** Ainda não existe tendência para ler;
- **o autor trabalha na área.** A Lucas Ferraz SEO, agência do autor, concorre em dois dos quatro segmentos. Ela fica fora das contagens, e cada edição informa quantas vezes isso aconteceu;
- **modelo não registrado no navegador.** Três edições não trazem o nome do modelo, porque ele não foi anotado na coleta;
- **API não é o aplicativo.** A edição de criação de sites usou APIs, e as respostas podem ser diferentes das que as pessoas veem.

Nenhum número daqui serve para prometer que uma IA vai recomendar uma empresa.

## Como repetir a medição

1. Copie as perguntas de uma edição ou escolha outras no [prompts-visibilidade-ia](https://github.com/LucasFerrazSEO/prompts-visibilidade-ia);
2. siga o [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol) para a sessão, as rodadas e as recusas;
3. guarde as respostas completas e classifique uma por uma;
4. preencha os [modelos](templates) e rode o validador:

```bash
python scripts/validate.py editions/2026-10-05-insurance-brokers
python scripts/build.py
python -m unittest discover -s tests
```

## Próximas edições

O plano é um segmento por vez: nova medição de escritórios de advocacia com o desenho completo e, depois, dentistas, médicos, fisioterapeutas, contadores e nutricionistas. Uma edição só entra depois de medida e conferida, por isso não há data prometida.

## Como contribuir

Você pode enviar uma nova edição de um segmento ou um segmento que ainda não está aqui. O [CONTRIBUTING.pt-BR.md](CONTRIBUTING.pt-BR.md) explica as regras, que incluem declarar conflito de interesse e nunca enviar nomes de empresas.

## Repositórios relacionados

- [seo-geo-studies](https://github.com/LucasFerrazSEO/seo-geo-studies/blob/main/README.pt-BR.md): os estudos completos, com DOI, por trás de três das quatro edições;
- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol/blob/main/README.pt-BR.md): como medir recomendação e citação por IA;
- [prompts-visibilidade-ia](https://github.com/LucasFerrazSEO/prompts-visibilidade-ia/blob/main/README.pt-BR.md): perguntas fixas por segmento;
- [seo-geo-skills](https://github.com/LucasFerrazSEO/seo-geo-skills/blob/main/README.pt-BR.md): skills de SEO e GEO para o Claude Code, uma delas para registrar rodadas de visibilidade em IA.

## Autor

[Lucas Ferraz](https://lucasferraz.com) é especialista em SEO, criação de sites e Generative Engine Optimization e fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licença

Dados e documentação sob [CC BY 4.0](LICENSE). Código (`scripts/`, `tests/` e o JSON Schema) sob a [licença MIT](LICENSE-CODE).
