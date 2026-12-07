# Citation audit — WP6b cited keys

Scope: the four distinct `\cite` keys in `wp6b_body.tex` and the shared
abstract; both manuscript wrappers include this same body. Volume, pages,
DOI, title and listed authors were compared with the records below. No
bibliographic field was added from memory. These checks establish citation
metadata, not independent verification of every material tensor or the
validity of a computational benchmark.

| Key | Verified journal, volume, issue, pages, year | DOI | Record used |
|---|---|---|---|
| `Zgonik1994` | Physical Review B **50**(9), 5941–5949 (1994) | `10.1103/PhysRevB.50.5941` | [APS publisher record](https://link.aps.org/doi/10.1103/PhysRevB.50.5941) confirms title, all nine authors, volume, first page and DOI; [PubMed record](https://pubmed.ncbi.nlm.nih.gov/9976963/) reports full page range. Publisher full text is access-restricted; this is not verification of the tensor table. |
| `Nakatani2016` | Acta Crystallographica Section B **72**(1), 151–159 (2016) | `10.1107/S2052520615022544` | [IUCr publisher record](https://journals.iucr.org/paper?S2052520615022544=). Issue 1 is supplied by the publisher and omitted rather than misstated in the existing BibTeX entry. |
| `EklundKarttunen2023` | Journal of Physical Chemistry C **127**(44), 21806–21815 (2023) | `10.1021/acs.jpcc.3c05513` | [Aalto author repository](https://aaltodoc.aalto.fi/items/c0a262b6-833e-48c5-815f-569a07fb3eee) and [ACS publisher record](https://pubs.acs.org/jpccck/article/127/44/21806/325832/Pyroelectric-Effect-in-Tetragonal-Ferroelectrics). SI S3 transcription was independently confirmed per the user; SI was not separately inspected in this audit. |
| `Pouladkhan2021` | Journal of American Science **17**(4), 1–8 (2021) | `10.7537/marsjas170421.01` | [Journal issue record](https://www.jofamericanscience.org/journals/am-sci/jas170421/) lists title, author, volume, pages and DOI; its page describes articles as online first for peer-review. DOI registration agency was not separately established. |

All four cited entries match the requested bibliographic fields. No citation
key was removed and no `[ref needed]` substitution was required for those
four entries. The Introduction still contains one separate `[ref needed]`
placeholder for a documented literature use of the omitted-expansion
simplification. Uncited entries retained in `references_FINEL.bib` were not
verified in this pass and will not be emitted by the current citation list.

WP6c: Yang, Jiashi, *An Introduction to the Theory of Piezoelectricity*,
Springer New York, copyright 2005, DOI 10.1007/b101799, electronic ISBN
978-0-387-23546-2. Publisher record https://link.springer.com/book/10.1007/b101799
verified; 2005 denotes copyright, not a claim about the eBook publication date.

## WP6f — Crossref and abstract-scope audit

The listed Whatmore1986 and KayVousden1949 entries already existed and were
updated with verified DOIs, not duplicated. Each DOI below resolved to a Crossref record with the stated first author,
year and journal, except the surname encoding noted for Goernandt. The
Crossref record for Kuang reports 2008 online and 2009 in print. Each item
below is **NOT READ IN FULL — abstract-level support only**; entries marked
intentionally uncited are retained in the bibliography but do not support a
manuscript claim. Metadata and limitations are in `results_wp6f/reference_checks.csv`.

| Key | Exact Introduction claim supported / status | Reading scope |
|---|---|---|
| Mindlin1974 | Governing equations for coupled thermopiezoelectric media. | **NOT READ IN FULL — abstract-level support only** |
| Nowacki1978 | General theorems for thermopiezoelectric media. | **NOT READ IN FULL — abstract-level support only** |
| Kuang2009 | A variational principle for generalized dynamical thermopiezoelectricity. | **NOT READ IN FULL — abstract-level support only** |
| Goernandt2002 | A finite-element concept for the fully coupled three-field problem. Crossref surname encoding is garbled; first-author spelling Görnandt confirmed from https://link.springer.com/article/10.1007/BF01170703. | **NOT READ IN FULL — abstract-level support only** |
| Ashida2000 | Plane-stress equations for a piezothermoelastic plate. | **NOT READ IN FULL — abstract-level support only** |
| Vel2001 | Generalized-plane-strain analysis of thermoelastic laminated plates. | **NOT READ IN FULL — abstract-level support only** |
| Vel2003 | Generalized-plane-strain analysis of thermopiezoelectric laminated plates. | **NOT READ IN FULL — abstract-level support only** |
| Curatolo2019 | For examined bimorphs, plane-stress and plane-strain assumptions differ and suit narrow and wide cases respectively. | **NOT READ IN FULL — abstract-level support only** |
| Luschi2019 | Geometrical criteria for selecting reduced beam descriptions. | **NOT READ IN FULL — abstract-level support only** |
| Maurini2006 | A piezoelectric beam model incorporating three-dimensional effects. | **NOT READ IN FULL — abstract-level support only** |
| Anticlastic2021 | Intentionally uncited: no permitted claim specified for this paper in WP6f. Crossref authors H. Salmani, U. Hanke, E. Halvorsen. | **NOT READ IN FULL — abstract-level support only** |
| Karthik2011 | Secondary pyroelectric contribution from thermal expansion and piezoelectric coupling. | **NOT READ IN FULL — abstract-level support only** |
| Tong2014 | Secondary piezoelectric/thermal-expansion response and its dependence on mechanical conditions. | **NOT READ IN FULL — abstract-level support only** |
| Arli2024 | Secondary pyroelectric response depends on clamping. | **NOT READ IN FULL — abstract-level support only** |
| Whatmore1986 | General pyroelectric applications/background. | **NOT READ IN FULL — abstract-level support only** |
| Bowen2014 | Pyroelectric energy-harvesting background. Publisher correction https://doi.org/10.1039/c5ee90029h exists; recorded only, not cited. | **NOT READ IN FULL — abstract-level support only** |
| Lang1969 | Pyroelectric coefficient of a barium titanate--calcium titanate ceramic measured; composition also reported via Eklund. Only Crossref abstract inspected in this work, not the full original. | **NOT READ IN FULL — abstract-level support only** |
| Megaw1946 | Intentionally uncited: publisher résumé supports phase transition but does not establish the requested opposite-sign linear expansion claim. Do not infer that sign claim from the available résumé. | **NOT READ IN FULL — abstract-level support only** |
| KayVousden1949 | Intentionally uncited: content not inspected; Crossref metadata only. | **NOT READ IN FULL — abstract-level support only** |

Karthik2011 and Tong2014 Crossref titles contained malformed MathML; formulae
were checked against their APS publisher abstract pages. No new reference is
represented as read in full. Eklund, Nakatani, Zgonik, Pouladkhan and Yang were
already in the bibliography; no duplicate entries were added.
