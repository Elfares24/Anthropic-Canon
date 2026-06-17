# Web search tool (Docs)

| Metadata | Nilai |
|---|---|
| Kategori | Claude Developer Platform & API |
| Jenis Sumber | Dokumentasi (docs.anthropic.com) |
| Tanggal Publikasi | — |
| Sumber (Source) | <https://docs.anthropic.com/en/docs/build-with-claude/tool-use/web-search-tool> |
| File Mentah | `_raw/web-search-tool-docs.txt` |

## Ringkasan (Bahasa Indonesia)

Dokumentasi **web search tool** — memberi Claude akses langsung ke konten web real-time untuk menjawab dengan informasi terkini melampaui knowledge cutoff, dengan sitasi sumber. Versi terbaru (`web_search_20260209`) mendukung **dynamic filtering** dengan model Claude Fable 5, Opus 4.8/4.7/4.6, Mythos 5/Preview, dan Sonnet 4.6 — Claude bisa menulis & menjalankan kode untuk memfilter hasil search sebelum mencapai context window, menyimpan hanya yang relevan & membuang sisanya, menghasilkan respons lebih akurat sambil mengurangi konsumsi token. Versi sebelumnya (`web_search_20250305`) tetap tersedia tanpa dynamic filtering.

## Kutipan Asli (English — verbatim excerpt)

> The web search tool gives Claude direct access to real-time web content, allowing it to answer questions with up-to-date information beyond its knowledge cutoff. The response includes citations for sources drawn from search results.
> >
> > The latest web search tool version (web_search_20260209) supports dynamic filtering with Claude Fable 5, Claude Opus 4.8, Claude Mythos 5, Claude Mythos Preview, Claude Opus 4.7, Claude Opus 4.6, and Claude Sonnet 4.6. Claude can write and execute code to filter search results before they reach the context window, keeping only relevant information and discarding the rest. This leads to more accurate responses while reducing token consumption. The previous tool version (web_search_20250305) remains available without dynamic filtering.
> >
> > For Claude Mythos Preview, web search is supported on the Claude API, Microsoft Foundry, and Vertex AI. Web search is not available for Mythos Preview on Amazon Bedrock or Claude Platform on AWS.

---
*Sumber resmi: <https://docs.anthropic.com/en/docs/build-with-claude/tool-use/web-search-tool>*