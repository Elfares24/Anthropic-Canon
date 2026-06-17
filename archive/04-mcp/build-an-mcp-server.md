# Build an MCP server (Docs)

| Metadata | Nilai |
|---|---|
| Kategori | Model Context Protocol (MCP) & Connectors |
| Jenis Sumber | Dokumentasi (docs.anthropic.com) |
| Tanggal Publikasi | — |
| Sumber (Source) | <https://modelcontextprotocol.io/quickstart/server> |
| File Mentah | `_raw/build-an-mcp-server.txt` |

## Ringkasan (Bahasa Indonesia)

Tutorial dokumentasi **membangun MCP server** untuk dipakai di Claude for Desktop dan client lain. Membangun server cuaca sederhana yang mengekspos dua tool: `get_alerts` dan `get_forecast`, lalu menghubungkannya ke MCP host (Claude for Desktop). Menjelaskan tiga jenis kapabilitas yang dapat disediakan MCP server: **Resources** (data mirip-file yang dibaca client, mis. respons API/isi file), **Tools** (fungsi yang dapat dipanggil), dan prompts. Server bisa terhubung ke client apa pun.

## Kutipan Asli (English — verbatim excerpt)

> Use this file to discover all available pages before exploring further.
> >
> > Get started building your own server to use in Claude for Desktop and other clients.
> >
> > In this tutorial, we’ll build a simple MCP weather server and connect it to a host, Claude for Desktop.
> >
> > We’ll build a server that exposes two tools: get_alerts and get_forecast. Then we’ll connect the server to an MCP host (in this case, Claude for Desktop):
> >
> > Servers can connect to any client. We’ve chosen Claude for Desktop here for simplicity, but we also have a guide on building your own client.
> >
> > Resources: File-like data that can be read by clients (like API responses or file contents)
> >
> > Tools: Functions that can be called by the LLM (with user approval)
> >
> > Prompts: Pre-written templates that help users accomplish specific tasks
> >
> > Let’s get started with building our weather server! You can find the complete code for what we’ll be building here.
> >
> > When implementing MCP servers, be careful about how you handle logging:

---
*Sumber resmi: <https://modelcontextprotocol.io/quickstart/server>*