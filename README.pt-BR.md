[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# multilingual-seo-geo-guide

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/multilingual-seo-geo-guide/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/multilingual-seo-geo-guide/actions/workflows/validate.yml)

Guia de **SEO e Generative Engine Optimization (GEO) para sites multi-idioma e multirregionais**: como montar as URLs da home, das páginas e do blog, quando usar `rel="alternate"` com `hreflang`, `canonical` e `x-default`, o que muda nas respostas das IAs e o que os cases com dados mostram, inclusive os que deram errado.

Criado e mantido por [Lucas Ferraz](https://lucasferraz.com), especialista em SEO e Generative Engine Optimization no Brasil, com conteúdo sob CC BY 4.0 e código sob licença MIT. Para citar, use **Cite this repository** no GitHub (`CITATION.cff`).

## Visão geral

| | |
|---|---|
| O que é | Guia prático com regras da documentação oficial, estudos com número e exemplos de código |
| Para quem | Profissionais de SEO e GEO, desenvolvedores e donos de site que vão abrir um segundo idioma ou país |
| O que inclui | Estrutura de URL, hreflang, canonical, x-default, tradução, IAs, migração, medição, checklist, 16 cases e estudos e a estrutura real de 14 sites |
| Dados | [`data/cases.json`](data/cases.json), [`data/url-structures.json`](data/url-structures.json) e as versões em CSV |
| Exemplos | [`examples/`](examples): `<head>`, sitemap, cabeçalho HTTP e JSON-LD |
| Conferido em | 2026-12-18 |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com) |

## Conteúdo

- [Resposta rápida](#resposta-rápida)
- [Idioma ou país](#idioma-ou-país)
- [Estrutura de URL](#estrutura-de-url)
- [Como sites grandes fazem](#como-sites-grandes-fazem)
- [hreflang](#hreflang)
- [Canonical](#canonical)
- [x-default e a home](#x-default-e-a-home)
- [Redirecionamento e seletor de idioma](#redirecionamento-e-seletor-de-idioma)
- [Tradução e conteúdo](#tradução-e-conteúdo)
- [GEO em vários idiomas](#geo-em-vários-idiomas)
- [Cases e estudos](#cases-e-estudos)
- [Migração](#migração)
- [Medição](#medição)
- [Checklist](#checklist)
- [Perguntas frequentes](#perguntas-frequentes)
- [Limitações](#limitações)
- [Fontes oficiais](#fontes-oficiais)
- [Saiba mais](#saiba-mais)
- [Repositórios relacionados](#repositórios-relacionados)
- [Licença](#licença)

## Resposta rápida

Para a maioria dos sites, a melhor escolha é **um domínio só, com subpasta por idioma ou país logo depois do domínio**, antes de qualquer outra pasta:

| Página | Versão original | Estados Unidos | Espanhol |
|---|---|---|---|
| Home | `example.com/` | `example.com/us/` | `example.com/es/` |
| Serviço | `example.com/servicos/seo/` | `example.com/us/services/seo/` | `example.com/es/servicios/seo/` |
| Post | `example.com/marketing/o-que-e-seo/` | `example.com/us/marketing/what-is-seo/` | `example.com/es/marketing/que-es-seo/` |

Em cada página:

1. **`canonical` apontando para ela mesma.** Nunca da versão traduzida para a original.
2. **`hreflang` com todas as versões, incluindo a própria**, igual em todas elas.
3. **`x-default`** na versão que deve atender quem não fala nenhum dos idiomas do site.
4. **Conteúdo, título, menu e slug no idioma da página.**
5. **Links visíveis para trocar de idioma**, sem redirecionar ninguém à força.

A subpasta é recomendação deste guia, por concentrar o site em um domínio e dar menos manutenção. O Google mostra prós e contras de cada estrutura e não elege uma vencedora.

## Idioma ou país

Decida isso antes das URLs, porque muda o código do `hreflang` e o nome da pasta.

| Situação | Pasta | hreflang |
|---|---|---|
| Um idioma para qualquer país | `/en/`, `/es/` | `en`, `es` |
| Preço, frete, moeda ou lei muda por país | `/us/`, `/mx/` | `en-US`, `es-MX` |
| Mais de um idioma no mesmo país | `/ca/en/`, `/ca/fr/` ou `/en-ca/`, `/fr-ca/` | `en-CA`, `fr-CA` |

- **O nome da pasta não segmenta nada sozinho.** A documentação do Google diz que o código no subdomínio não define o público e que o mapeamento precisa ser explícito. É razoável aplicar a mesma leitura às pastas: quem informa o alvo é o `hreflang`.
- **`/es/` é ambíguo.** Pode ser espanhol ou Espanha. Com `hreflang="es"`, ele vale para o idioma em qualquer país. Para a Espanha, use `es-ES`.
- **Misturar os dois tipos funciona.** Uma versão `/us/` (país) pode conviver com `/es/` (idioma), desde que o `hreflang` diga o que cada uma é.
- **Comece por idioma.** Abra versão por país só quando algo muda de verdade para o leitor. Páginas quase iguais no mesmo idioma competem entre si.

## Estrutura de URL

| Estrutura | Exemplo | A favor | Contra | Quando usar |
|---|---|---|---|---|
| Subpasta | `example.com/us/` | Fácil de montar, pouca manutenção, um servidor | Separar os sites é mais difícil, o país não fica óbvio na URL | Padrão para a maioria |
| Subdomínio | `us.example.com` | Fácil de montar, permite servidores diferentes | O usuário não sabe se `de` é idioma ou país | Times ou plataformas separados |
| Domínio de país | `example.es` | Alvo geográfico claro, sites bem separados | Caro, mais infraestrutura, só um país por domínio | Operação local forte ou exigência legal |
| Parâmetro | `example.com?lang=es` | Nenhum | Não recomendado pelo Google | Não usar |

Prós e contras vêm da [documentação do Google](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites). A coluna "Quando usar" é recomendação deste guia.

**Ordem das pastas: idioma primeiro.** Prefira `/us/blog/categoria/slug/` a `/blog/us/categoria/slug/`. Não há posição oficial do Google sobre essa ordem. O motivo é prático: um prefixo só separa a versão inteira no Search Console, no analytics, no sitemap e nas regras do servidor.

**Slug e categoria: traduza.** O Google recomenda palavras no idioma do público na URL. Shopify, Ahrefs e Hostinger traduzem slugs, como `/blog/what-is-shopify` e `/br/blog/o-que-e-shopify`. Notion e Deel mantêm o slug em inglês em posts que conferimos. As duas formas funcionam com `hreflang`, porque a ligação entre as versões não depende do slug.

**Outras regras de URL:** hífen no lugar de underscore, UTF-8 com percent-encoding nos links quando houver caractere especial, e uma URL própria para cada idioma, nunca a mesma URL trocando o texto por cookie ou navegador.

## Como sites grandes fazem

Estrutura lida no HTML de 14 sites conhecidos em 2026-12-18. Nos oito sites de subpasta com área de conteúdo localizada, o idioma vem sempre antes do blog.

<!-- BEGIN:structures -->
| Site | Estrutura | Home padrão | Home dos EUA | Home do Brasil ou em português | Área de conteúdo padrão | Área em português | x-default na home |
|---|---|---|---|---|---|---|---|
| Wise | subpasta | `/` | `/us/` | `/br/` | `/gb/blog/` | `/br/blog/` | sim |
| Shopify | subpasta | `/` | `/` | `/br` | `/blog` | `/br/blog` | sim |
| Notion | subpasta | `/` | `/` | `/pt` | `/blog` | `/pt/blog` | sim |
| Ahrefs | subpasta | `/` | `/` | `/pt` | `/blog/` | `/pt/blog/` | sim |
| Deel | subpasta | `/` | `/` | `/pt/` | `/blog/` | `/pt/blog/` | sim |
| Hostinger | subpasta | `/` | `/` | `/br` | `/tutorials/` | `/br/tutoriais/` | sim |
| Slack | subpasta | `/` | `/` | `/intl/pt-br` | `/blog` | `/intl/pt-br/blog` | sim |
| Canva | subpasta | `/` | `/` | `/pt_br/` | `/learn/` | `/pt_br/aprenda/` | sim |
| Stripe | subpasta | `/` | `/` | `/br` | n/a | n/a | sim |
| Cloudflare | subpasta | `/` | `/` | `/pt-br/` | n/a | n/a | sim |
| Apple | subpasta | `/` | `/` | `/br/` | n/a | n/a | não |
| HubSpot | subdomínio e domínio de país | `www.hubspot.com` | `www.hubspot.com` | `br.hubspot.com` | `blog.hubspot.com` | `br.hubspot.com/blog` | sim |
| Semrush | subdomínio | `www.semrush.com` | `www.semrush.com` | `pt.semrush.com` | `www.semrush.com/blog/` | `pt.semrush.com/blog/` | não |
| Airbnb | domínio de país | `www.airbnb.com` | `www.airbnb.com` | `www.airbnb.com.br` | n/a | n/a | não |
<!-- END:structures -->

`n/a` = sem versão localizada conferida. A amostra é de conveniência: mostra prática comum, não prova de resultado. A Ahrefs hoje redireciona `/blog/es/` para `/es/blog/`.

## hreflang

O `hreflang` diz ao Google quais páginas são versões da mesma página para outro idioma ou país.

```html
<link rel="canonical" href="https://example.com/us/marketing/what-is-seo/">
<link rel="alternate" hreflang="pt-BR" href="https://example.com/marketing/o-que-e-seo/">
<link rel="alternate" hreflang="en-US" href="https://example.com/us/marketing/what-is-seo/">
<link rel="alternate" hreflang="es" href="https://example.com/es/marketing/que-es-seo/">
<link rel="alternate" hreflang="x-default" href="https://example.com/us/marketing/what-is-seo/">
```

As quatro linhas `alternate` são idênticas nas três páginas. Só o `canonical` muda.

**Regras do Google**

- **Reciprocidade:** se duas páginas não apontam uma para a outra, as tags são ignoradas.
- **Autorreferência:** cada versão lista a si mesma e todas as outras.
- **URL completa**, com `https://`.
- **Código de idioma ISO 639-1**, com país ISO 3166-1 alpha-2 opcional. País sozinho é inválido.
- **Um método basta:** HTML, [cabeçalho HTTP](examples/http-header.txt) ou [sitemap](examples/sitemap.xml) são equivalentes para o Google.
- **Versão parcial é aceita:** dá para usar só nas páginas que têm tradução.

| Errado | Certo | Motivo |
|---|---|---|
| `en-UK` | `en-GB` | O código do Reino Unido é GB, e UK não tem efeito |
| `es-419` | `es` | O Google não aceita o código da América Latina |
| `us` | `en-US` | País sem idioma é inválido |
| `pt_BR` | `pt-BR` | O hreflang usa hífen. O underscore é do `og:locale` |

**Só entra no grupo a página que tem equivalente.** Post sem tradução não aponta para a home do outro idioma.

**Qual método escolher:** HTML para sites pequenos e médios, sitemap quando há muitos idiomas e cabeçalho HTTP para PDF. O Yandex deixou de ler as versões de idioma no sitemap, então use o HTML se ele importa para você.

**O `hreflang` não traduz, não aumenta autoridade e não detecta o idioma.** O Google identifica o idioma pelo texto visível, não pelo atributo `lang` nem pela URL. Mantenha o `lang` mesmo assim, por acessibilidade e por recomendação do W3C.

## Canonical

| Caso | Canonical |
|---|---|
| Página traduzida | Para ela mesma |
| Mesmo idioma, países diferentes, conteúdo com diferença real | Para ela mesma, com hreflang entre elas |
| Mesmo idioma, conteúdo igual em duas URLs | Escolha a preferida e aponte para ela, ou mantenha só uma página |
| URL com parâmetro de campanha ou filtro | Para a URL limpa do mesmo idioma |

- O Google recomenda o canonical autorreferente e pede que, com `hreflang`, o canonical fique **no mesmo idioma**.
- Versões localizadas só contam como duplicadas quando o conteúdo principal fica sem tradução. Traduzir só menu e rodapé cria esse problema.
- Uma página com canonical para outra URL não deveria estar no `hreflang`. Os dois sinais se contradizem.
- Uma página só pode atender dois códigos: `en` e `en-US` podem apontar para a mesma URL.

## x-default e a home

O `x-default` indica a página para quem não combina com nenhum idioma listado. Ele é opcional, e o Google aceita três usos: seletor de idioma, página de destino para países sem versão ou simplesmente a versão que você considera padrão.

A home na raiz (`/`) pode ser a versão original. Ela não precisa redirecionar nem virar seletor.

**O `x-default` não precisa ser a raiz.** Um site brasileiro com versão em inglês costuma ganhar mais apontando o `x-default` para `/us/` ou `/en/`, porque um visitante da Alemanha ou do Japão tem mais chance de ler inglês do que português. É uma escolha de público, não uma regra técnica.

## Redirecionamento e seletor de idioma

- **Não redirecione por IP nem por idioma do navegador.** O Google pede para evitar, porque o usuário e o buscador podem não ver todas as versões. O Googlebot costuma acessar dos Estados Unidos e sem `Accept-Language`.
- **Sugira em vez de forçar:** um aviso discreto com link para a outra versão resolve.
- **O seletor leva para a mesma página no outro idioma**, com link `<a href>` comum no HTML.
- **Escreva o idioma na própria língua:** Português, English, Español.
- **Evite bandeira para idioma.** Bandeira representa país, e a recomendação é do W3C.

## Tradução e conteúdo

- **Traduzir em escala sem valor é risco.** A política de spam do Google cita tradução automatizada entre as transformações usadas para gerar muitas páginas com pouco valor. Usar IA não é proibido: o problema é publicar volume sem revisão nem utilidade.
- **Refaça a pesquisa de palavras-chave em cada idioma.** A busca real do outro país raramente é a tradução literal.
- **Localize o que muda a decisão:** moeda, preço, medida, lei, prazo, exemplo, depoimento, telefone e formulário.
- **Traduza também** título, meta description, texto alternativo, dados estruturados, mensagens de erro e e-mails.
- **Não misture idiomas na página.** O Google recomenda um idioma só para conteúdo e navegação.
- **Comece por poucas páginas completas**, as que vendem e os posts que as sustentam, em vez do site inteiro traduzido pela metade.
- **Link interno fica no mesmo idioma.** O post em inglês aponta para o serviço em inglês.

## GEO em vários idiomas

Generative Engine Optimization (GEO) é o trabalho para a marca ser entendida, citada e recomendada pelas respostas de IA.

**O que é documentado**

- AI Overviews e AI Mode usam os sistemas normais da Busca do Google. Não há marcação especial, e o Google diz que não usa `llms.txt`.
- O Bing recomenda `hreflang` e avisa que [páginas regionais quase iguais](https://blogs.bing.com/webmaster/December-2025/Does-Duplicate-Content-Hurt-SEO-and-AI-Search-Visibility) contam como conteúdo duplicado e dificultam a escolha da versão certa pelas IAs.
- As páginas da OpenAI, da Anthropic e da Perplexity sobre seus robôs não falam em `hreflang`. Isso não prova que ignoram, só que não há confirmação.

**O que os estudos indicam**

- A maioria das fontes citadas está no idioma da pergunta, com variação grande entre as IAs.
- O ChatGPT faz parte das buscas em inglês mesmo quando a pergunta está em outro idioma.
- Cobrir o mesmo tema por completo em dois idiomas apareceu junto de mais citações. Ter um seletor e poucas páginas traduzidas, não.

**O que fazer com isso**

1. Tenha uma página completa e rastreável por idioma para cada tema que importa, com a resposta no texto.
2. Se o público pergunta em português ou espanhol, avalie uma boa versão em inglês dos temas em que você tem dado próprio, porque parte da pesquisa das IAs passa por ali.
3. Coloque no topo de cada versão um link visível para as outras. Se a IA mandar o leitor para o idioma errado, ele se acha.
4. Mantenha nome da marca, endereço, serviços e autor iguais em todas as versões.
5. Libere os robôs de busca das IAs no `robots.txt` e no firewall, e não os mande para outra versão pelo IP.
6. Use `inLanguage` e `translationOfWork` nos dados estruturados para descrever a relação entre as versões ([exemplo](examples/article.jsonld)). Não encontramos estudo que ligue isso a mais citações.

**Sem evidência até aqui:** `llms.txt` por idioma, `sameAs` ou Wikidata em vários idiomas como causa de citação.

## Cases e estudos

Cada linha traz o tipo de evidência. Só um dos casos é teste controlado, e relato de quem vende o serviço vale menos que medição independente.

### SEO

<!-- BEGIN:cases-seo -->
| Case | Data | Evidência | O que aconteceu | Limites |
|---|---|---|---|---|
| [SearchPilot, UK to US wording](https://searchpilot.com/resources/case-studies/seo-split-test-lessons-localising-product-content-for-us-site) | 2021-03-23 | teste controlado | Trocar termos britânicos por americanos (trousers por pants) em páginas de produto trouxe cerca de 24% mais tráfego orgânico, com significância estatística | Uma loja de moda, mesmo idioma, duração não informada |
| [Clarks, country domains to clarks.eu folders](https://www.sistrix.com/?p=69252) | 2020 | observacional | O índice de visibilidade caiu cerca de 97% na Espanha, 92% na França e 61% na Alemanha. A análise achou redirecionamentos em cadeia passando por /en/ e nenhum hreflang | Visão externa da Sistrix, com troca de plataforma ao mesmo tempo. Mostra o risco da execução, não que subpasta seja pior |
| [Asda, subdomain to folder](https://www.sistrix.com/?p=175081) | 2025-11-18 | observacional | A visibilidade estava 12% menor uma semana depois da mudança e se recuperou por completo em cerca de três meses | Site de um idioma só. Serve como referência de risco e prazo |
| [mention.com, subdomain to folder](https://ahrefs.com/blog/pt/subdominio-vs-subdiretorio) | 2016 | observacional | A Ahrefs não viu aumento real de tráfego depois da mudança | Um site, leitura visual, sem vários idiomas |
| [SE Ranking, URL structures in 15 markets](https://seranking.com/blog/subdomains-vs-subdirectories-research/) | 2024-03-29 | observacional | Em cerca de 20 mil palavras-chave, subdomínios eram 3% das estruturas encontradas e subpastas tinham mais de 20% das posições do top 3 | Só e-commerce transacional. Conta presença, que depende do que as marcas grandes escolhem |
| [Ahrefs, hreflang on 374,756 domains](https://ahrefs.com/blog/hreflang-study) | 2023-08-10 | observacional | 67% tinham ao menos um problema: 56,3% sem x-default, 18% sem autorreferência, 16,9% apontando para página redirecionada ou quebrada, 15,3% sem link de retorno | Conta erros, não efeito no ranqueamento. O x-default é opcional |
| [HTTP Archive, Web Almanac 2025](https://almanac.httparchive.org/en/2025/seo) | 2025 | observacional | Cerca de 20% das páginas trazem hreflang, contra 9 a 10% em 2024 | Mede adoção, não qualidade nem resultado |
| [Ahrefs, blog in Spanish](https://ahrefs.com/blog/localization-seo/) | 2025-06-20 | relato da própria empresa | De 5.400 para mais de 22 mil visitas em 18 meses, com pesquisa local de palavras-chave e trabalho de localização em vez de tradução pura | A empresa conta o próprio caso e mudou várias coisas ao mesmo tempo |
| [Reddit, machine translation at scale](https://www.gsqi.com/marketing-blog/reddit-ai-translations-drop/) | 2026-07-09 | observacional | Milhões de URLs traduzidas por IA ranquearam em 2025 e depois caíram forte em vários países perto da core update de maio de 2026 e da spam update de junho de 2026 | Causa atribuída pelo analista com ferramentas de terceiros |
| [Ahrefs, Google translated pages](https://ahrefs.com/blog/google-is-stealing-your-international-search-traffic-with-automated-translations) | 2025-06-02 | observacional | Páginas em translate.google.com somavam 377 milhões de visitas orgânicas estimadas por mês, 36,9 milhões delas no Brasil. O Google ocupa o espaço quando falta página local | Estimativa de ferramenta, e a leitura de tráfego perdido é do autor |
| [CSA Research, 8,709 consumers in 29 countries](https://csa-research.com/Blogs-Events/CSA-in-the-Media/Press-Releases/Consumers-Prefer-their-Own-Language) | 2020-07-07 | pesquisa de opinião | 76% preferem comprar com informação no próprio idioma e 40% dizem nunca comprar em sites de outro idioma | Preferência declarada, não comportamento. Só o comunicado foi lido |
<!-- END:cases-seo -->

### GEO

<!-- BEGIN:cases-geo -->
| Case | Data | Evidência | O que aconteceu | Limites |
|---|---|---|---|---|
| [Weglot and Ellipsis, 1.14 million AI citations](https://www.weglot.com/blog/multilingual-geo-study-2026) | 2026-12-17 | observacional | Sites que cobrem o mesmo tema em inglês e espanhol tiveram taxa de citação de 22,9%, contra 11,6% em um idioma só. Sites com poucas páginas traduzidas não tiveram vantagem geral | A Weglot vende tradução. Só inglês e espanhol, correlação |
| [Temso, 7 million AI citations in 6 languages](https://www.temso.ai/data/-Lost-in-Translation-How-AI-Models-Handle-Local-Language-Sources) | 2026-04-20 | observacional | Fontes no idioma da pergunta: 85,4% nos AI Overviews, 76,7% no Copilot, 70,2% no ChatGPT, 51,7% no Grok | Estudo de fornecedor, prompts comerciais, sem português |
| [Peec AI, 20 million ChatGPT fan-out queries](https://peec.ai/blog/chatgpt-searches-in-english-even-when-you-don-t) | 2026-09-21 | observacional | 43% das buscas que o ChatGPT faz para prompts em outros idiomas são em inglês. Em português, 87,6% das conversas tiveram ao menos uma busca em inglês, em espanhol 66,7% | Dado de fornecedor, só ChatGPT |
| [Independent test, which language version AI links to](https://www.gsqi.com/marketing-blog/ai-search-hreflang-multilingual-queries/) | 2025-12-01 | observacional | O Copilot e, quase sempre, o AI Mode levaram ao idioma certo. ChatGPT, Perplexity e Claude muitas vezes levaram à página em inglês dos EUA. Os AI Overviews variaram | Teste de um especialista com três exemplos principais |
| [Faux Polyglot (NAACL 2025, arXiv 2407.05502)](https://arxiv.org/abs/2407.05502) | 2025-02-11 | acadêmico, laboratório | Modelos de linguagem favoreceram informação no idioma da consulta, tanto ao recuperar quanto ao responder | Estudo de laboratório, não os produtos comerciais. Lido o resumo |
<!-- END:cases-geo -->

### Números que não se confirmam

<!-- BEGIN:unconfirmed -->
| Afirmação | O que a fonte diz |
|---|---|
| O hreflang trouxe 15% mais tráfego em três meses (case de agência) | A página de 2013 fala de páginas indexadas (230 mil para 655 mil), e os 15% não estão nela ([link](https://www.seerinteractive.com/insights/case-study-the-impact-of-hreflang-tag)) |
| 75% dos sites multi-idioma têm erro de hreflang (Semrush) | A página da Semrush lida mostra 58% com conflito no código-fonte, em 20 mil sites, sem data ([link](https://www.semrush.com/blog/the-most-common-hreflang-mistakes-infographic/)) |
| Sites traduzidos têm 327% mais visibilidade em IA (Weglot, primeiro estudo) | O estudo de 2026 da mesma empresa não achou o mesmo efeito para o rótulo de site traduzido em AI Overviews e ChatGPT. O que se destacou foi cobrir o mesmo tema nos dois idiomas ([link](https://www.weglot.com/blog/multilingual-geo-study-2026)) |
| SEO multi-idioma aumenta o tráfego em 58% em média (Ahrefs) | O número está lá, de uma amostra pequena de marcas grandes, sem explicar como o aumento foi calculado ([link](https://ahrefs.com/blog/multilingual-seo)) |
<!-- END:unconfirmed -->

**O que dá para tirar dos cases**

- Adaptar a linguagem ao país tem o melhor suporte: é o único resultado de teste controlado.
- Trocar de estrutura não dá ganho garantido e pode custar meses. Se a atual funciona, mexa pouco.
- Execução pesa mais que o modelo: redirecionamento em cadeia e falta de `hreflang` aparecem no pior caso.
- Volume de páginas traduzidas por máquina pode subir rápido e cair rápido.

## Migração

1. Exporte todas as URLs com tráfego, links e posição.
2. Monte o mapa de uma URL antiga para uma nova, no mesmo idioma.
3. Use redirecionamento permanente de um salto só. Nunca mande tudo para a home.
4. Atualize canonical, hreflang, sitemap, links internos e dados estruturados no mesmo dia.
5. Evite trocar plataforma, layout e texto junto com as URLs.
6. Comece por um idioma menor, quando der, e só depois migre o principal.
7. Acompanhe por pasta durante pelo menos três meses.

## Medição

| O que medir | Onde |
|---|---|
| Cliques e impressões por versão | Search Console, filtro de página por prefixo (`/us/`, `/es/`) e de país |
| Aparição em AI Overviews e AI Mode | Search Console, relatório de IA generativa, por página e país |
| Citações no Copilot e no Bing | Bing Webmaster Tools, AI Performance |
| Versão errada na busca | Search Console, país dos Estados Unidos com páginas fora de `/us/` |
| Resposta das outras IAs | Mesmas perguntas em cada idioma, em datas fixas, anotando a URL citada |
| Conversão por idioma | Analytics, página de entrada por pasta |

Crie uma propriedade de prefixo por pasta no Search Console (`https://example.com/us/`). O antigo relatório de segmentação internacional foi descontinuado, e o `hreflang` continua valendo.

## Checklist

**Estratégia**
- [ ] Cada versão tem público, oferta e atendimento naquele idioma ou país.
- [ ] A escolha entre idioma e país está escrita, com o código de cada pasta.

**URLs**
- [ ] Uma URL por idioma, com o prefixo logo após o domínio.
- [ ] Slugs e categorias no idioma da página.

**Sinais**
- [ ] Canonical para a própria página, no mesmo idioma.
- [ ] hreflang recíproco, com autorreferência e URL completa.
- [ ] Todas as URLs do hreflang respondem 200, são indexáveis e canônicas.
- [ ] Códigos válidos (`en-GB`, `pt-BR`, `es`).
- [ ] `x-default` escolhido pelo público, não por hábito.
- [ ] `lang` no `<html>` e `og:locale` corretos.

**Experiência**
- [ ] Sem redirecionamento por IP ou navegador.
- [ ] Seletor leva à mesma página no outro idioma.
- [ ] Título, menu, formulário e mensagens traduzidos.

**GEO**
- [ ] Temas principais completos em cada idioma.
- [ ] Robôs de busca das IAs liberados em todas as versões.
- [ ] Dados da marca iguais entre os idiomas.

## Perguntas frequentes

### O que é melhor, subpasta, subdomínio ou domínio de país?

Subpasta é a melhor escolha para a maioria dos sites, porque mantém tudo em um domínio e dá menos manutenção. O domínio de país faz sentido com operação local forte. O subdomínio serve quando os times ou as plataformas são separados.

### A versão em inglês deve ter canonical para a versão em português?

Não. Cada versão aponta o canonical para ela mesma. O Google pede canonical no mesmo idioma, e a relação entre as traduções é declarada pelo `hreflang`.

### O blog fica em /us/blog/ ou em /blog/us/?

Prefira `/us/blog/`. O Google não tem posição oficial sobre a ordem, mas o idioma no começo facilita medir e administrar a versão inteira, e é o padrão nos oito sites de subpasta com conteúdo localizado que conferimos.

### Preciso de hreflang se tenho só dois idiomas?

É recomendado. O Google pode achar as versões sozinho, mas indicar de forma explícita costuma ser melhor, principalmente em páginas parecidas ou no mesmo idioma para países diferentes.

### Tradução por IA prejudica o ranqueamento?

Tradução por IA não é proibida. O risco é publicar muitas páginas sem revisão e sem valor para o leitor, o que pode violar a política de conteúdo em escala do Google.

### As IAs respeitam o hreflang?

Não há confirmação da OpenAI, da Anthropic ou da Perplexity. Em um teste com poucos exemplos, Copilot e AI Mode acertaram mais o idioma do link, enquanto ChatGPT, Perplexity e Claude levaram muitas vezes à página em inglês.

## Limitações

- Nenhuma regra deste guia garante posição no Google nem citação por IA.
- Vários estudos são de empresas que vendem tradução ou monitoramento. O conflito está indicado em cada linha.
- Não encontramos case brasileiro com dado verificável nem teste controlado público de `hreflang`.
- A estrutura dos sites foi lida do Brasil, em uma data, e pode mudar.
- Baidu, Naver e Seznam não foram avaliados.

## Fontes oficiais

- Google: [sites multirregionais e multilíngues](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites), [versões localizadas e hreflang](https://developers.google.com/search/docs/specialty/international/localized-versions), [páginas que se adaptam à localidade](https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages), [URLs duplicadas e canonical](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), [estrutura de URL](https://developers.google.com/search/docs/crawling-indexing/url-structure), [x-default](https://developers.google.com/search/blog/2023/05/x-default), [políticas de spam](https://developers.google.com/search/docs/essentials/spam-policies), [recursos de IA na Busca](https://developers.google.com/search/docs/appearance/ai-features), [relatório de IA generativa](https://support.google.com/webmasters/answer/16984139), [fim da segmentação internacional](https://support.google.com/webmasters/answer/12474899)
- Microsoft Bing: [conteúdo duplicado e visibilidade em IA](https://blogs.bing.com/webmaster/December-2025/Does-Duplicate-Content-Hurt-SEO-and-AI-Search-Visibility), [AI Performance](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview)
- Yandex: [páginas localizadas](https://yandex.com/support/webmaster/en/yandex-indexing/locale-pages)
- Robôs de IA: [OpenAI](https://platform.openai.com/docs/bots), [Anthropic](https://support.claude.com/en/articles/8896518), [Perplexity](https://docs.perplexity.ai/guides/bots)
- Padrões: [W3C, idioma no HTML](https://www.w3.org/International/questions/qa-html-language-declarations), [W3C, seletor e bandeiras](https://www.w3.org/International/questions/qa-site-conneg), [RFC 5646](https://www.rfc-editor.org/rfc/rfc5646.html), [Open Graph](https://ogp.me/), [schema.org translationOfWork](https://schema.org/translationOfWork)
- Plataformas: [WordPress](https://wordpress.org/documentation/article/multilingual-wordpress/) (precisa de plugin), [Shopify](https://help.shopify.com/en/manual/markets/seo) (hreflang automático), [Next.js](https://nextjs.org/docs/app/api-reference/functions/generate-metadata) (`alternates.languages`)

## Saiba mais

- [Checklist técnico de migração](https://lucasferraz.com/blog/checklist-tecnico-de-migracao/)
- [Crawlers de IA no log do servidor](https://lucasferraz.com/blog/crawlers-de-ia-no-log-do-servidor/)
- [Como observar o query fan-out](https://lucasferraz.com/blog/como-observar-query-fan-out/)
- [Consultoria de SEO](https://lucasferrazseo.com/servicos/consultoria-de-seo/) da Lucas Ferraz SEO

## Repositórios relacionados

- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists)
- [ai-bots-list](https://github.com/LucasFerrazSEO/ai-bots-list)
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br)
- [awesome-generative-engine-optimization](https://github.com/LucasFerrazSEO/awesome-generative-engine-optimization)

Correções e novos cases com dados são bem-vindos, veja [CONTRIBUTING.md](CONTRIBUTING.md).

## Licença

Conteúdo sob [CC BY 4.0](LICENSE) e código sob [MIT](LICENSE-CODE). Os estudos citados pertencem a quem os publicou.
