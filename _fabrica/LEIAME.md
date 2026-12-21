# Fábrica do site (como colocar uma apostila nova no ar)

1. Abra `_fabrica/catalogo.json` e copie um produto existente.
2. Troque os dados: `slug` (vira o endereço, ex.: `pc-pe` → /pc-pe/), sigla, órgão, cargo, banca, `banca_id`,
   `uf`, `area` (policia, educacao, saude, tribunais, fiscal, administrativo, bancos, municipal, militar, legislativo),
   `nivel` (fundamental, medio, tecnico, superior), data da prova (AAAA-MM-DD), capa, ofertas com o link da Hotmart.
3. Página do produto:
   - `"pagina": "gerada"` → o gerador cria a página no modelo padrão (veja os campos em `exemplo-produto.json`:
     h1, lead, distribuicao, fatos, modulos, kit, amostras, faq, edital_ref, sem_vinculo).
   - `"pagina": "propria"` → página feita à mão; o gerador só põe o card na vitrine e não mexe na pasta.
4. Coloque as imagens (capa em /img/, amostras na pasta do produto).
5. Rode na raiz do repositório: `python3 _fabrica/gerar.py`
   (refaz a home, /metodo/, as páginas geradas, /modelo-produto/ e o sitemap.xml).
6. Confira e faça commit/push em `main`: o Render publica sozinho.

Regras: sem depoimento inventado, sem preço "de/por", sem promessa de aprovação. Os números da faixa da home
(concursos, bancas, questões) são calculados a partir do catálogo: preencha `questoes` com o total real.
/modelo-produto/ é só a vitrine do modelo (noindex, fora do sitemap).
