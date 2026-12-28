# Árvore Peres Ramos — atualização de 28/12/2026

Pessoa de referência: Silvio Roberto Peres Ramos. Ramos e Nadotti pelo lado paterno; Peres, Alcaraz, Bergamo e Martins pelo lado materno.

**Esta versão pública tem 62 pessoas e 67 referências de documentação/pesquisa.** A versão privada contém 76 pessoas. Novos colaterais sem evidência segura de idade histórica ou falecimento não foram publicados. A visualização compartilhável anonimiza as pessoas que podem estar vivas; seus dados recentes ficam fora do JSON público.

## Arquivos

- `familia.json`: base compatível com os campos descritos em `referencias/09-pagina.md`.
- `para-a-familia.html`: visualização pública autônoma, com árvore circular, cidades quando conhecidas, fontes, cronologia, lugares, livro e questões abertas.
- `evidencias/`: certidão histórica de Lorca e fotografias das duas inscrições funerárias; revisar antes de publicar. As fotos de árvores familiares e capturas contendo possíveis pessoas vivas não foram incorporadas a este pacote.

## Principais avanços e limites

- **Antonio Bergamo Martins**: falecimento confirmado pela família em 28/12/2026; data e local desconhecidos. Filiação indicada nos perfis ainda necessita de certidão.

- **Agostina Perez Martinez**: lápide indica nascimento em 15/05/1906 e falecimento em 09/04/1973. Pais e naturalidade seguem desconhecidos. Rosa Martinez Corrêa aparece na mesma placa e foi confirmada pela família como irmã de Walter; sua filiação ainda não foi demonstrada.
- **Juan Alcaraz Jordán / João Alcarás Jordan**: certidão de Lorca registra 13/06/1900; lápide indica 13/01/1900 e falecimento em 30/12/1974. O mês da certidão foi mantido como preferencial; divergência anotada.
- **Walter Alcaras Peres**: perfil colaborativo indica nascimento em Valparaíso (1937), óbito em Catanduva (2009), e sepultamento em Irapuã. Certidão civil pendente.
- **Bergamo e Pianca**: os perfis de Angelo, Catharina, Antonio e Rosa Trevisiol apoiam a pesquisa italiana. O conflito sobre os pais de Catharina permanece aberto. Michele Bergamo e Maria Fontana são pistas da geração precedente.
- **Martins e Costa**: os batismos originais de Guilhermina (1877) e António José (1903) e o casamento dos trisavós (1902) identificam Meles/Ala, Nozelos/Arcas e Lamalonga, e quatro novos pentavós. A mãe de Guilhermina é Bárbara dos Santos nos dois documentos diretos; Maria de Jesus no batismo de 1903 é divergência anotada. A ligação documental a Justina e atos próprios dos ascendentes permanecem pendentes.
- **Imigração espanhola**: duas homônimas de Agustina Perez Martinez encontradas na Hospedaria foram descartadas por incompatibilidade de idade.

A certidão espanhola identifica os pais de Juan. Não confunda a confirmação desses dois vínculos com a prova do elo entre Juan e as gerações brasileiras. A nota de cada ligação no JSON é independente das datas, relatos e fotografias.

## Regenerar no modelo original

Na raiz do repositório:

```bash
python3 ferramentas/montar.py familias/peres-ramos/familia.json --so-conferir
python3 ferramentas/montar.py familias/peres-ramos/familia.json familias/peres-ramos/para-a-familia.html --compartilhar
```

A página incluída no pacote é uma visualização pública compatível com essa base, produzida separadamente; o comando acima permite continuar usando sempre o modelo original.

Consulte [o README principal](../../README.md) e o [SKILL.md](../../SKILL.md).
