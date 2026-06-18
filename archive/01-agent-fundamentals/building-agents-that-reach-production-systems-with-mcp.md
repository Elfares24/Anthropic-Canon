# Building agents that reach production systems with MCP

| Metadata | Nilai |
|---|---|
| Kategori | Fundamental Agen AI & Pola Arsitektur |
| Jenis Sumber | Blog (claude.com / anthropic.com/news) |
| Tanggal Publikasi | 2026-04-22 |
| Sumber (Source) | <https://claude.com/blog/building-agents-that-reach-production-systems-with-mcp> |
| File Mentah | `_raw/building-agents-that-reach-production-systems-with-mcp.txt` |

## Ringkasan (Bahasa Indonesia)

Membandingkan tiga cara menghubungkan agen ke sistem eksternal: **direct API calls** (cocok untuk satu agen ke satu layanan, tapi menderita masalah integrasi M×N saat skala), **CLI**, dan **MCP**. Menjelaskan mengapa agen produksi cenderung berlabuh pada MCP — yaitu adanya *common layer* antara agen dan layanan yang dapat dipakai ulang lintas platform agen, menghilangkan integrasi bespoke dengan auth/deskripsi tool/edge-case sendiri-sendiri. Disertai pola-pola membangun integrasi MCP yang efektif untuk produksi.

## Kutipan Asli (English — verbatim excerpt)

> Agents are only as useful as the systems they can reach. Teams tend to converge on three approaches for connecting them to external systems—direct API calls, CLIs, and MCP. This post lays out where each fits, why production agents tend to land on MCP, and the patterns for building those integrations effectively.
> >
> > We generally see three paths for connecting agents to external systems: direct API calls, CLIs, and MCP. Each makes sense somewhere, depending on what you're building. The key distinction is whether there's a common layer between agents and services, and how far that layer reaches.
> >
> > The agent calls your API directly—either by writing code that issues HTTP requests inside a code-execution sandbox, or through a generic function-calling tool. This is where most teams start, and it works fine for one agent talking to one service, or a small number of integrations that don't need to be reused across agent platforms.

---
*Sumber resmi: <https://claude.com/blog/building-agents-that-reach-production-systems-with-mcp>*

<!-- Link diperbarui 2026-06-18: migrasi www.anthropic.com → claude.com (URL lama 404, diganti ke URL resmi hidup). -->
