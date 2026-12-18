**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# multilingual-seo-geo-guide

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/multilingual-seo-geo-guide/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/multilingual-seo-geo-guide/actions/workflows/validate.yml)

A guide to **SEO and Generative Engine Optimization (GEO) for multilingual and multi-regional websites**: how to build the URLs of the home, pages and blog, when to use `rel="alternate"` with `hreflang`, `canonical` and `x-default`, what changes in AI answers, and what case studies with data show, including the ones that went wrong.

Created and maintained by [Lucas Ferraz](https://lucasferraz.com), SEO and Generative Engine Optimization specialist in Brazil, with content under CC BY 4.0 and code under the MIT license. To cite it, use **Cite this repository** on GitHub (`CITATION.cff`).

## At a glance

| | |
|---|---|
| What it is | Practical guide with rules from official documentation, studies with numbers and code examples |
| Who it is for | SEO and GEO professionals, developers and site owners about to open a second language or country |
| What it includes | URL structure, hreflang, canonical, x-default, translation, AI search, migration, measurement, checklist, 16 cases and studies and the real structure of 14 sites |
| Data | [`data/cases.json`](data/cases.json), [`data/url-structures.json`](data/url-structures.json) and CSV versions |
| Examples | [`examples/`](examples): `<head>`, sitemap, HTTP header and JSON-LD |
| Checked on | 2026-12-18 |
| Author | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), founder of [Lucas Ferraz SEO](https://lucasferrazseo.com) |

## Contents

- [Quick answer](#quick-answer)
- [Language or country](#language-or-country)
- [URL structure](#url-structure)
- [What large sites do](#what-large-sites-do)
- [hreflang](#hreflang)
- [Canonical](#canonical)
- [x-default and the home](#x-default-and-the-home)
- [Redirects and language switcher](#redirects-and-language-switcher)
- [Translation and content](#translation-and-content)
- [GEO in several languages](#geo-in-several-languages)
- [Cases and studies](#cases-and-studies)
- [Migration](#migration)
- [Measurement](#measurement)
- [Checklist](#checklist)
- [FAQ](#faq)
- [Limitations](#limitations)
- [Official sources](#official-sources)
- [Learn more](#learn-more)
- [Related repositories](#related-repositories)
- [License](#license)

## Quick answer

For most sites, the best choice is **a single domain with one folder per language or country right after the domain**, before any other folder:

| Page | Original version | United States | Spanish |
|---|---|---|---|
| Home | `example.com/` | `example.com/us/` | `example.com/es/` |
| Service | `example.com/servicos/seo/` | `example.com/us/services/seo/` | `example.com/es/servicios/seo/` |
| Post | `example.com/marketing/o-que-e-seo/` | `example.com/us/marketing/what-is-seo/` | `example.com/es/marketing/que-es-seo/` |

On every page:

1. **`canonical` pointing to the page itself.** Never from the translated version to the original.
2. **`hreflang` listing every version, including the page itself**, identical on all of them.
3. **`x-default`** on the version that should serve people who speak none of the site's languages.
4. **Content, title, menu and slug in the language of the page.**
5. **Visible links to switch language**, without forcing a redirect on anyone.

The folder is this guide's recommendation, because it keeps the site on one domain and takes less maintenance. Google lists pros and cons of each structure and does not pick a winner.

## Language or country

Decide this before the URLs, because it changes the `hreflang` code and the folder name.

| Situation | Folder | hreflang |
|---|---|---|
| One language for any country | `/en/`, `/es/` | `en`, `es` |
| Price, shipping, currency or law changes by country | `/us/`, `/mx/` | `en-US`, `es-MX` |
| More than one language in the same country | `/ca/en/`, `/ca/fr/` or `/en-ca/`, `/fr-ca/` | `en-CA`, `fr-CA` |

- **The folder name targets nothing on its own.** Google's documentation says the code in the subdomain does not define the audience and that the mapping must be explicit. It is reasonable to read folders the same way: `hreflang` is what states the target.
- **`/es/` is ambiguous.** It can mean Spanish or Spain. With `hreflang="es"` it stands for the language in any country. For Spain, use `es-ES`.
- **Mixing both types works.** A `/us/` version (country) can live next to `/es/` (language), as long as `hreflang` says what each one is.
- **Start with language.** Open a country version only when something really changes for the reader. Near-identical pages in the same language compete with each other.

## URL structure

| Structure | Example | Pros | Cons | When to use |
|---|---|---|---|---|
| Folder | `example.com/us/` | Easy to set up, low maintenance, one host | Harder to separate sites, country not obvious in the URL | Default for most sites |
| Subdomain | `us.example.com` | Easy to set up, allows different servers | Users cannot tell whether `de` is a language or a country | Separate teams or platforms |
| Country domain | `example.es` | Clear geotargeting, sites well separated | Expensive, more infrastructure, one country per domain | Strong local operation or legal requirement |
| Parameter | `example.com?lang=es` | None | Not recommended by Google | Do not use |

Pros and cons come from [Google's documentation](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites). The "When to use" column is this guide's recommendation.

**Folder order: language first.** Prefer `/us/blog/category/slug/` to `/blog/us/category/slug/`. Google has no official position on this order. The reason is practical: a single prefix isolates the whole version in Search Console, analytics, the sitemap and server rules.

**Slug and category: translate them.** Google recommends words in the audience's language in the URL. Shopify, Ahrefs and Hostinger translate slugs, as in `/blog/what-is-shopify` and `/br/blog/o-que-e-shopify`. Notion and Deel keep the English slug in posts we checked. Both work with `hreflang`, because the link between versions does not depend on the slug.

**Other URL rules:** hyphens instead of underscores, UTF-8 with percent-encoding in links when there are special characters, and a separate URL for each language, never the same URL changing its text by cookie or browser.

## What large sites do

Structure read from the HTML of 14 well known sites on 2026-12-18. In the eight folder-based sites with a localized content hub, the language always comes before the blog.

<!-- BEGIN:structures -->
| Site | Structure | Default home | US home | Brazil or Portuguese home | Default content hub | Hub in Portuguese | x-default on the home |
|---|---|---|---|---|---|---|---|
| Wise | folder | `/` | `/us/` | `/br/` | `/gb/blog/` | `/br/blog/` | yes |
| Shopify | folder | `/` | `/` | `/br` | `/blog` | `/br/blog` | yes |
| Notion | folder | `/` | `/` | `/pt` | `/blog` | `/pt/blog` | yes |
| Ahrefs | folder | `/` | `/` | `/pt` | `/blog/` | `/pt/blog/` | yes |
| Deel | folder | `/` | `/` | `/pt/` | `/blog/` | `/pt/blog/` | yes |
| Hostinger | folder | `/` | `/` | `/br` | `/tutorials/` | `/br/tutoriais/` | yes |
| Slack | folder | `/` | `/` | `/intl/pt-br` | `/blog` | `/intl/pt-br/blog` | yes |
| Canva | folder | `/` | `/` | `/pt_br/` | `/learn/` | `/pt_br/aprenda/` | yes |
| Stripe | folder | `/` | `/` | `/br` | n/a | n/a | yes |
| Cloudflare | folder | `/` | `/` | `/pt-br/` | n/a | n/a | yes |
| Apple | folder | `/` | `/` | `/br/` | n/a | n/a | no |
| HubSpot | subdomain and country domain | `www.hubspot.com` | `www.hubspot.com` | `br.hubspot.com` | `blog.hubspot.com` | `br.hubspot.com/blog` | yes |
| Semrush | subdomain | `www.semrush.com` | `www.semrush.com` | `pt.semrush.com` | `www.semrush.com/blog/` | `pt.semrush.com/blog/` | no |
| Airbnb | country domain | `www.airbnb.com` | `www.airbnb.com` | `www.airbnb.com.br` | n/a | n/a | no |
<!-- END:structures -->

`n/a` = no localized version checked. This is a convenience sample: it shows common practice, not proof of results. Ahrefs now redirects `/blog/es/` to `/es/blog/`.

## hreflang

`hreflang` tells Google which pages are versions of the same page for another language or country.

```html
<link rel="canonical" href="https://example.com/us/marketing/what-is-seo/">
<link rel="alternate" hreflang="pt-BR" href="https://example.com/marketing/o-que-e-seo/">
<link rel="alternate" hreflang="en-US" href="https://example.com/us/marketing/what-is-seo/">
<link rel="alternate" hreflang="es" href="https://example.com/es/marketing/que-es-seo/">
<link rel="alternate" hreflang="x-default" href="https://example.com/us/marketing/what-is-seo/">
```

The four `alternate` lines are identical on the three pages. Only the `canonical` changes.

**Google's rules**

- **Return links:** if two pages do not point to each other, the tags are ignored.
- **Self-reference:** each version lists itself and all the others.
- **Full URL**, with `https://`.
- **ISO 639-1 language code**, with an optional ISO 3166-1 alpha-2 country. A country alone is invalid.
- **One method is enough:** HTML, [HTTP header](examples/http-header.txt) and [sitemap](examples/sitemap.xml) are equivalent for Google.
- **Partial use is accepted:** you can use it only on pages that have a translation.

| Wrong | Right | Why |
|---|---|---|
| `en-UK` | `en-GB` | The code for the United Kingdom is GB, and UK has no effect |
| `es-419` | `es` | Google does not support the Latin America code |
| `us` | `en-US` | A country without a language is invalid |
| `pt_BR` | `pt-BR` | hreflang uses a hyphen. The underscore belongs to `og:locale` |

**Only pages with an equivalent enter the group.** An untranslated post does not point to the home of the other language.

**Which method to choose:** HTML for small and medium sites, sitemap when there are many languages and HTTP header for PDF files. Yandex no longer reads language versions from the sitemap, so use HTML if it matters to you.

**`hreflang` does not translate, add authority or detect language.** Google identifies the language from the visible text, not from the `lang` attribute or the URL. Keep `lang` anyway, for accessibility and because the W3C recommends it.

## Canonical

| Case | Canonical |
|---|---|
| Translated page | To itself |
| Same language, different countries, real difference in content | To itself, with hreflang between them |
| Same language, same content on two URLs | Choose the preferred one and point to it, or keep a single page |
| URL with campaign or filter parameters | To the clean URL in the same language |

- Google recommends a self-referential canonical and asks that, with `hreflang`, the canonical stay **in the same language**.
- Localized versions only count as duplicates when the main content remains untranslated. Translating just the menu and footer creates that problem.
- A page whose canonical points to another URL should not be in the `hreflang` group. The two signals contradict each other.
- One page can serve two codes: `en` and `en-US` can point to the same URL.

## x-default and the home

`x-default` marks the page for people who match none of the listed languages. It is optional, and Google accepts three uses: a language selector, a landing page for countries without a version, or simply the version you consider the default.

The home at the root (`/`) can be the original version. It does not need to redirect or become a selector.

**`x-default` does not have to be the root.** A Brazilian site with an English version usually has more to gain by pointing `x-default` to `/us/` or `/en/`, because a visitor from Germany or Japan is more likely to read English than Portuguese. It is an audience choice, not a technical rule.

## Redirects and language switcher

- **Do not redirect by IP or browser language.** Google asks you to avoid it, because users and search engines may not see every version. Googlebot usually comes from the United States and sends no `Accept-Language`.
- **Suggest instead of forcing:** a discreet notice with a link to the other version is enough.
- **The switcher goes to the same page in the other language**, with a regular `<a href>` link in the HTML.
- **Write each language in its own language:** Português, English, Español.
- **Avoid flags for languages.** A flag stands for a country, and this is a W3C recommendation.

## Translation and content

- **Translating at scale without value is a risk.** Google's spam policy names automated translation among the transformations used to generate many pages with little value. Using AI is not forbidden: the problem is publishing volume with no review and no usefulness.
- **Redo keyword research in each language.** What people really search in another country is rarely the literal translation.
- **Localize what changes the decision:** currency, price, units, law, deadlines, examples, testimonials, phone and form.
- **Also translate** the title, meta description, alt text, structured data, error messages and emails.
- **Do not mix languages on a page.** Google recommends a single language for content and navigation.
- **Start with a few complete pages**, the ones that sell and the posts that support them, instead of a whole site half translated.
- **Internal links stay in the same language.** The English post points to the English service.

## GEO in several languages

Generative Engine Optimization (GEO) is the work that helps a brand be understood, cited and recommended by AI answers.

**What is documented**

- AI Overviews and AI Mode use the regular Google Search systems. There is no special markup, and Google says it does not use `llms.txt`.
- Bing recommends `hreflang` and warns that [near-identical regional pages](https://blogs.bing.com/webmaster/December-2025/Does-Duplicate-Content-Hurt-SEO-and-AI-Search-Visibility) count as duplicate content and make it harder for AI systems to choose the right version.
- The OpenAI, Anthropic and Perplexity pages about their bots do not mention `hreflang`. That does not prove they ignore it, only that there is no confirmation.

**What studies suggest**

- Most cited sources are in the language of the question, with wide variation between AI systems.
- ChatGPT runs part of its searches in English even when the question is in another language.
- Covering the same topic fully in two languages appeared together with more citations. Having a switcher and a few translated pages did not.

**What to do with this**

1. Have one complete, crawlable page per language for each topic that matters, with the answer in the text.
2. If your audience asks in Portuguese or Spanish, consider a good English version of the topics where you have your own data, because part of the AI research goes through English.
3. Put a visible link to the other versions at the top of each one. If the AI sends the reader to the wrong language, they can find their way.
4. Keep brand name, address, services and author the same in every version.
5. Allow the AI search bots in `robots.txt` and in the firewall, and do not send them to another version by IP.
6. Use `inLanguage` and `translationOfWork` in structured data to describe how versions relate ([example](examples/article.jsonld)). We found no study linking this to more citations.

**No evidence so far:** `llms.txt` per language, `sameAs` or Wikidata in several languages as a cause of citation.

## Cases and studies

Each row states the type of evidence. Only one of the cases is a controlled test, and a report by whoever sells the service is worth less than an independent measurement.

### SEO

<!-- BEGIN:cases-seo -->
| Case | Date | Evidence | What happened | Limits |
|---|---|---|---|---|
| [SearchPilot, UK to US wording](https://searchpilot.com/resources/case-studies/seo-split-test-lessons-localising-product-content-for-us-site) | 2021-03-23 | controlled test | Swapping British for American terms (trousers to pants) on product pages brought about 24% more organic traffic, statistically significant | One fashion store, same language, duration not stated |
| [Clarks, country domains to clarks.eu folders](https://www.sistrix.com/?p=69252) | 2020 | observational | Visibility index fell about 97% in Spain, 92% in France and 61% in Germany. The analysis found redirect chains through /en/ and no hreflang | Outside view by Sistrix, with a platform change at the same time. It shows the risk of execution, not that folders are worse |
| [Asda, subdomain to folder](https://www.sistrix.com/?p=175081) | 2025-11-18 | observational | Visibility was 12% down one week after the move and fully recovered after about three months | Single language site. Useful as a reference of risk and time |
| [mention.com, subdomain to folder](https://ahrefs.com/blog/pt/subdominio-vs-subdiretorio) | 2016 | observational | Ahrefs saw no real traffic increase after the move | One site, visual reading, not multilingual |
| [SE Ranking, URL structures in 15 markets](https://seranking.com/blog/subdomains-vs-subdirectories-research/) | 2024-03-29 | observational | In about 20,000 keywords, subdomains were 3% of the structures found and folders held over 20% of the top 3 positions | Transactional e-commerce only. It counts presence, which depends on what big brands choose |
| [Ahrefs, hreflang on 374,756 domains](https://ahrefs.com/blog/hreflang-study) | 2023-08-10 | observational | 67% had at least one issue: 56.3% without x-default, 18% without self-reference, 16.9% pointing to redirected or broken pages, 15.3% without return links | Counts errors, not effect on ranking. x-default is optional |
| [HTTP Archive, Web Almanac 2025](https://almanac.httparchive.org/en/2025/seo) | 2025 | observational | About 20% of pages carry hreflang, against 9 to 10% in 2024 | Measures adoption, not quality or result |
| [Ahrefs, blog in Spanish](https://ahrefs.com/blog/localization-seo/) | 2025-06-20 | self-reported | From 5,400 to over 22,000 visits in 18 months, with local keyword research and localization work instead of plain translation | The company tells its own case and changed several things at once |
| [Reddit, machine translation at scale](https://www.gsqi.com/marketing-blog/reddit-ai-translations-drop/) | 2026-07-09 | observational | Millions of AI translated URLs ranked in 2025 and then dropped heavily across countries around the May 2026 core update and the June 2026 spam update | Cause attributed by the analyst with third-party tools |
| [Ahrefs, Google translated pages](https://ahrefs.com/blog/google-is-stealing-your-international-search-traffic-with-automated-translations) | 2025-06-02 | observational | Pages on translate.google.com had an estimated 377 million organic visits a month, 36.9 million of them in Brazil. Google fills the gap when there is no local page | Tool estimate, and the reading of lost traffic is the author's |
| [CSA Research, 8,709 consumers in 29 countries](https://csa-research.com/Blogs-Events/CSA-in-the-Media/Press-Releases/Consumers-Prefer-their-Own-Language) | 2020-07-07 | survey | 76% prefer to buy with information in their own language and 40% say they never buy from sites in other languages | Stated preference, not behavior. Only the press release was read |
<!-- END:cases-seo -->

### GEO

<!-- BEGIN:cases-geo -->
| Case | Date | Evidence | What happened | Limits |
|---|---|---|---|---|
| [Weglot and Ellipsis, 1.14 million AI citations](https://www.weglot.com/blog/multilingual-geo-study-2026) | 2026-12-17 | observational | Sites covering the same topic in English and Spanish were cited in 22.9% of cases, against 11.6% for one language. Sites with only a handful of translated pages had no overall advantage | Weglot sells translation. Only English and Spanish, correlation |
| [Temso, 7 million AI citations in 6 languages](https://www.temso.ai/data/-Lost-in-Translation-How-AI-Models-Handle-Local-Language-Sources) | 2026-04-20 | observational | Sources in the language of the question: 85.4% in AI Overviews, 76.7% in Copilot, 70.2% in ChatGPT, 51.7% in Grok | Vendor study, commercial prompts, Portuguese not included |
| [Peec AI, 20 million ChatGPT fan-out queries](https://peec.ai/blog/chatgpt-searches-in-english-even-when-you-don-t) | 2026-09-21 | observational | 43% of the searches ChatGPT runs for prompts in other languages are in English. In Portuguese, 87.6% of conversations had at least one search in English, in Spanish 66.7% | Vendor data, ChatGPT only |
| [Independent test, which language version AI links to](https://www.gsqi.com/marketing-blog/ai-search-hreflang-multilingual-queries/) | 2025-12-01 | observational | Copilot and, almost always, AI Mode linked to the right language. ChatGPT, Perplexity and Claude often linked to the US English page. AI Overviews varied | Test by one specialist with three main examples |
| [Faux Polyglot (NAACL 2025, arXiv 2407.05502)](https://arxiv.org/abs/2407.05502) | 2025-02-11 | academic, laboratory | Language models favored information in the language of the query, both when retrieving and when answering | Laboratory study, not the commercial products. Abstract read |
<!-- END:cases-geo -->

### Numbers that do not hold up

<!-- BEGIN:unconfirmed -->
| Claim | What the source says |
|---|---|
| Hreflang brought 15% more traffic in three months (agency case) | The 2013 page reports indexed pages (230 thousand to 655 thousand), and the 15% is not in it ([link](https://www.seerinteractive.com/insights/case-study-the-impact-of-hreflang-tag)) |
| 75% of multilingual sites have hreflang errors (Semrush) | The Semrush page read shows 58% with conflicts in the source code, over 20,000 sites, with no date ([link](https://www.semrush.com/blog/the-most-common-hreflang-mistakes-infographic/)) |
| Translated sites get 327% more AI visibility (Weglot, first study) | The 2026 study by the same company did not find the same effect for the translated site label in AI Overviews and ChatGPT. Covering the same topic in both languages is what stood out ([link](https://www.weglot.com/blog/multilingual-geo-study-2026)) |
| Multilingual SEO lifts traffic by 58% on average (Ahrefs) | The number is there, from a small sample of big brands, with no explanation of how the lift was calculated ([link](https://ahrefs.com/blog/multilingual-seo)) |
<!-- END:unconfirmed -->

**What to take from the cases**

- Adapting wording to the country has the best support: it is the only controlled test result.
- Changing structure brings no guaranteed gain and can cost months. If yours works, change little.
- Execution weighs more than the model: chained redirects and missing `hreflang` show up in the worst case.
- A large volume of machine translated pages can rise fast and fall fast.

## Migration

1. Export every URL with traffic, links and positions.
2. Map one old URL to one new URL, in the same language.
3. Use single-hop permanent redirects. Never send everything to the home.
4. Update canonical, hreflang, sitemap, internal links and structured data on the same day.
5. Avoid changing platform, layout and text together with the URLs.
6. Start with a smaller language when possible, and migrate the main one later.
7. Monitor by folder for at least three months.

## Measurement

| What to measure | Where |
|---|---|
| Clicks and impressions per version | Search Console, page filter by prefix (`/us/`, `/es/`) and country filter |
| Presence in AI Overviews and AI Mode | Search Console, generative AI report, by page and country |
| Citations in Copilot and Bing | Bing Webmaster Tools, AI Performance |
| Wrong version in search | Search Console, country United States with pages outside `/us/` |
| Answers of other AI systems | The same questions in each language, on fixed dates, noting the URL cited |
| Conversion by language | Analytics, landing page by folder |

Create one URL-prefix property per folder in Search Console (`https://example.com/us/`). The old International Targeting report was discontinued, and `hreflang` remains supported.

## Checklist

**Strategy**
- [ ] Each version has an audience, an offer and support in that language or country.
- [ ] The choice between language and country is written down, with the code of each folder.

**URLs**
- [ ] One URL per language, with the prefix right after the domain.
- [ ] Slugs and categories in the language of the page.

**Signals**
- [ ] Canonical to the page itself, in the same language.
- [ ] Reciprocal hreflang, with self-reference and full URL.
- [ ] Every hreflang URL returns 200, is indexable and canonical.
- [ ] Valid codes (`en-GB`, `pt-BR`, `es`).
- [ ] `x-default` chosen for the audience, not out of habit.
- [ ] Correct `lang` on `<html>` and `og:locale`.

**Experience**
- [ ] No redirect by IP or browser.
- [ ] The switcher goes to the same page in the other language.
- [ ] Title, menu, form and messages translated.

**GEO**
- [ ] Main topics complete in each language.
- [ ] AI search bots allowed on every version.
- [ ] Brand data the same across languages.

## FAQ

### Which is better, folder, subdomain or country domain?

A folder is the best choice for most sites, because it keeps everything on one domain and takes less maintenance. A country domain makes sense with a strong local operation. A subdomain fits when teams or platforms are separate.

### Should the English version have a canonical to the original version?

No. Each version points its canonical to itself. Google asks for a canonical in the same language, and the relation between translations is declared with `hreflang`.

### Should the blog be at /us/blog/ or /blog/us/?

Prefer `/us/blog/`. Google has no official position on the order, but the language at the start makes the whole version easier to measure and manage, and it is the pattern in the eight folder-based sites with localized content that we checked.

### Do I need hreflang with only two languages?

It is recommended. Google may find the versions on its own, but stating them is usually best, especially for similar pages or the same language for different countries.

### Does AI translation hurt rankings?

AI translation is not forbidden. The risk is publishing many pages with no review and no value for the reader, which may violate Google's scaled content policy.

### Do AI systems respect hreflang?

There is no confirmation from OpenAI, Anthropic or Perplexity. In a test with few examples, Copilot and AI Mode got the language of the link right more often, while ChatGPT, Perplexity and Claude often led to the English page.

## Limitations

- No rule in this guide guarantees a Google position or an AI citation.
- Several studies come from companies that sell translation or monitoring. The conflict is stated in each row.
- We found no Brazilian case with verifiable data and no public controlled test of `hreflang`.
- The structure of the sites was read from Brazil, on one date, and may change.
- Baidu, Naver and Seznam were not evaluated.

## Official sources

- Google: [multi-regional and multilingual sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites), [localized versions and hreflang](https://developers.google.com/search/docs/specialty/international/localized-versions), [locale-adaptive pages](https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages), [duplicate URLs and canonical](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), [URL structure](https://developers.google.com/search/docs/crawling-indexing/url-structure), [x-default](https://developers.google.com/search/blog/2023/05/x-default), [spam policies](https://developers.google.com/search/docs/essentials/spam-policies), [AI features in Search](https://developers.google.com/search/docs/appearance/ai-features), [generative AI report](https://support.google.com/webmasters/answer/16984139), [end of International Targeting](https://support.google.com/webmasters/answer/12474899)
- Microsoft Bing: [duplicate content and AI visibility](https://blogs.bing.com/webmaster/December-2025/Does-Duplicate-Content-Hurt-SEO-and-AI-Search-Visibility), [AI Performance](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview)
- Yandex: [localized pages](https://yandex.com/support/webmaster/en/yandex-indexing/locale-pages)
- AI bots: [OpenAI](https://platform.openai.com/docs/bots), [Anthropic](https://support.claude.com/en/articles/8896518), [Perplexity](https://docs.perplexity.ai/guides/bots)
- Standards: [W3C, language in HTML](https://www.w3.org/International/questions/qa-html-language-declarations), [W3C, switcher and flags](https://www.w3.org/International/questions/qa-site-conneg), [RFC 5646](https://www.rfc-editor.org/rfc/rfc5646.html), [Open Graph](https://ogp.me/), [schema.org translationOfWork](https://schema.org/translationOfWork)
- Platforms: [WordPress](https://wordpress.org/documentation/article/multilingual-wordpress/) (needs a plugin), [Shopify](https://help.shopify.com/en/manual/markets/seo) (automatic hreflang), [Next.js](https://nextjs.org/docs/app/api-reference/functions/generate-metadata) (`alternates.languages`)

## Learn more

These pages are written in Brazilian Portuguese.

- [Technical migration checklist](https://lucasferraz.com/blog/checklist-tecnico-de-migracao/)
- [AI crawlers in the server log](https://lucasferraz.com/blog/crawlers-de-ia-no-log-do-servidor/)
- [How to observe query fan-out](https://lucasferraz.com/blog/como-observar-query-fan-out/)
- [SEO consulting](https://lucasferrazseo.com/servicos/consultoria-de-seo/) by Lucas Ferraz SEO

## Related repositories

- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists)
- [ai-bots-list](https://github.com/LucasFerrazSEO/ai-bots-list)
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br)
- [awesome-generative-engine-optimization](https://github.com/LucasFerrazSEO/awesome-generative-engine-optimization)

Corrections and new cases with data are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Content under [CC BY 4.0](LICENSE) and code under [MIT](LICENSE-CODE). The studies cited belong to their publishers.
