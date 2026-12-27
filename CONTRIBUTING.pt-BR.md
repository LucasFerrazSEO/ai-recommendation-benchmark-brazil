[English](CONTRIBUTING.md) · **Português (Brasil)**

# Como contribuir

Você pode contribuir com uma nova edição de um segmento que já está aqui, com um segmento novo no Brasil ou com uma correção.

## Antes de medir

1. Escreva as perguntas e não as altere durante a edição. Nenhuma marca pode aparecer nelas;
2. escolha as superfícies, o canal, as cidades e o número de rodadas, e use o mesmo desenho em todas as superfícies;
3. siga o [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol/blob/main/README.pt-BR.md);
4. guarde todas as respostas completas, inclusive as recusas. Uma edição sem as respostas guardadas não é aceita.

Uma edição `complete` tem ao menos duas rodadas por pergunta em cada superfície. Com uma rodada, ou com perguntas diferentes por superfície, use `pilot`.

## Como enviar uma edição

1. Crie a pasta `editions/AAAA-MM-DD-segmento/`, com o primeiro dia da medição;
2. copie e preencha o [`templates/edition.json`](templates/edition.json) e o [`templates/cells.csv`](templates/cells.csv);
3. no `cells.csv`, escreva uma linha para a edição, uma para cada superfície e, quando houver cidades, uma para cada cidade;
4. em `mention_counts`, escreva quantas respostas nomearam cada empresa, da maior para a menor, com ponto e vírgula: `7;4;1`. Os nomes ficam com você;
5. deixe vazio o que não foi medido. Nunca estime e nunca escreva zero no lugar;
6. rode `python scripts/validate.py`, `python scripts/build.py` e `python -m unittest discover -s tests`;
7. abra um pull request e diga onde as respostas estão guardadas.

## O que é recusado

- Dado inventado, estimado ou simulado, inclusive resposta escrita por um modelo para imitar outro;
- nome de empresa ou de pessoa, em qualquer arquivo ou no pull request;
- dado de cliente sem autorização escrita;
- edição feita para promover uma empresa, com perguntas que a favorecem ou sem conflito de interesse declarado;
- respostas obtidas contra os termos de uma plataforma.

O mantenedor pode pedir uma amostra das respostas guardadas, em particular, antes de aceitar uma edição. Se você trabalha para uma empresa do segmento medido, declare isso em `conflict_of_interest`, deixe a empresa fora das contagens e registre em `author_company` quantas menções saíram.

## Correções

Abra uma issue com o arquivo, a linha e o que está errado. Todo número corrigido entra no [changelog](CHANGELOG.md) com o valor antigo.

Ao contribuir, você concorda com a publicação dos dados sob CC BY 4.0 e do código sob a licença MIT.
