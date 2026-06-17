# MCP tunnels (Docs)

| Metadata | Nilai |
|---|---|
| Kategori | Model Context Protocol (MCP) & Connectors |
| Jenis Sumber | Dokumentasi (docs.anthropic.com) |
| Tanggal Publikasi | — |
| Sumber (Source) | <https://docs.anthropic.com/en/docs/agents-and-tools/mcp-tunnels> |
| File Mentah | `_raw/mcp-tunnels-docs.txt` |

## Ringkasan (Bahasa Indonesia)

Dokumentasi **MCP tunnels** — menghubungkan Claude ke MCP server yang berjalan di jaringan privat Anda secara aman, tanpa membuka port inbound atau mengekspos layanan ke internet publik. Traffic mengalir lewat koneksi outbound-only, jadi tidak perlu membuka firewall inbound atau allowlist rentang IP Anthropic. Masih beta (research preview, perlu request access), bergantung pada penyedia jaringan pihak ketiga (Cloudflare). Stack tunnel terdiri dari dua komponen yang berjalan di dalam jaringan Anda. Eligible untuk Zero Data Retention & HIPAA BAA.

## Kutipan Asli (English — verbatim excerpt)

> Securely connect Claude to MCP servers running in your private network without opening inbound ports or exposing services to the public internet.
> >
> > MCP tunnels let you connect Claude to Model Context Protocol (MCP) servers that run inside your private network. Traffic flows over an outbound-only connection, so you don't need to open inbound firewall ports, expose services to the public internet, or allowlist Anthropic's IP ranges on your origin.
> >
> > MCP tunnels are in beta (research preview). Request access to try them. They are provided "as-is" without any uptime, support, or continuity commitment, and they depend on a third-party network provider (Cloudflare) that makes no availability commitment for the underlying transport. Anthropic may modify or discontinue MCP tunnels at any time.
> >
> > For Zero Data Retention and HIPAA BAA eligibility, see API and data retention.
> >
> > The tunnel stack is two components that run inside your network:

---
*Sumber resmi: <https://docs.anthropic.com/en/docs/agents-and-tools/mcp-tunnels>*