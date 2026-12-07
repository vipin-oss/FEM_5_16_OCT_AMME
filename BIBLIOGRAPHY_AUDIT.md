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
