#!/usr/bin/env python3
"""
Generator arsip kanonik Claude & Anthropic — v2 (self-healing).

Membaca 86 file Markdown artikel yang sudah jadi (ringkasan ID + kutipan
asli EN) langsung dari folder sumber, mengekstrak metadata dari isi tiap
file, lalu:
  - menyusun ulang per kategori ke archive/<NN-slug-kategori>/
  - menyalin file mentah (_raw/<slug>.txt) bila tersedia
  - merekonstruksi manifest.json (yang aslinya terpotong saat upload)
  - menghasilkan index per kategori + INDEX global + README utama

Doctrine PUBLIC-SAFE: file .zip skill & file token/kredensial
(hrmss.agntt, dff.gnspark*, buultt.boot.sh*) DIKECUALIKAN.
"""
import json, os, re, shutil, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = "/home/user/uploaded_files"
ARCHIVE = os.path.join(ROOT, "archive")
RAW = os.path.join(ROOT, "_raw")

# Judul kategori -> id folder bernomor
CAT_TITLE_TO_ID = {
    "Fundamental Agen AI & Pola Arsitektur": "01-agent-fundamentals",
    "Claude Code (Agentic Coding)": "02-claude-code",
    "Agent Skills": "03-skills",
    "Model Context Protocol (MCP) & Connectors": "04-mcp",
    "Context, Memory & Prompt Caching": "05-context-memory",
    "Claude Managed Agents": "06-managed-agents",
    "Claude Developer Platform & API": "07-platform-api",
    "Enterprise, Security & Legal": "08-enterprise-security-legal",
    "Claude Cowork & Produktivitas": "09-cowork-productivity",
}
CAT_ORDER = list(CAT_TITLE_TO_ID.values())
CAT_ID_TO_TITLE = {v: k for k, v in CAT_TITLE_TO_ID.items()}

# Peta slug -> nama file .txt mentah (untuk menyalin _raw)
RAW_MAP = {
    "what-is-model-context-protocol": "whtt iss.mdell.cntxtr protcoll.cnnctt yourr ai wrldd.q.q.w..txt",
    "common-workflow-patterns-for-ai-agents": "cmmon.wrkfloww.pttrn.fr.ai.agntt.q.q.q.q.q.q.txt",
    "building-multi-agent-systems": "buildingg.mltii.agntt.systemm.howw.usee..whenn.and.howw.usee.themm.q.q.q..txt",
    "multi-agent-coordination-patterns": "mlti.agnt.coordination.pttrn.five.approachh.and.when.to.use.themm..qq.q.q..txt",
    "building-agents-that-reach-production-systems-with-mcp": "buildingg.agntt.that.reachh.prdction.system.wthh.mcp.q.q.q.q.q.q.txt",
    "introduction-to-agentic-coding": "intrdctionn.too agntcc cdonggmq.q.q..q.txt",
    "claude-code-overview-docs": "claudee.codee.docss.q.q.q.q.qq.q..txt",
    "claude-code-on-the-web": "claude.codee.in thee webb.q.q.q.q..txt",
    "choose-a-permission-mode": "choosee a prmsssion modee.q.q.q..txt",
    "auto-mode-for-claude-code": "auto mode for.claude code.1.q.q.q.1.txt",
    "eliminate-prompts-with-auto-mode": "elimintae.promot.wthh.auto.mode.q.q.q.q.q..txt",
    "beyond-permission-prompts": "byndd.prmssionn.prmptt.1.q.q.q.q.qq.txt",
    "configure-sandboxed-bash-tool": "cnfgure.sndboxx.bshh.toolss..qq.q.q.txt",
    "using-claude-md-files": "using claude.md.filess cstomizing.claude code fr you cide base.q.q.q.q..txt",
    "claude-code-session-management-1m-context": "usingg.claude.code.ssion.mngmnt.and.1M.cntxt.q.q.q.q...txt",
    "introducing-routines-in-claude-code": "routness.in.claude.code.q..qqq.txt",
    "automate-work-with-routines": "automate.wrk.wrhh.routness.q.q.qq.txt",
    "introducing-dynamic-workflows-in-claude-code": "dynmcc.wrkfloww.fr.claude.q.q.q.1.txt",
    "a-harness-for-every-task-dynamic-workflows": "a.hrness.fr.everyy.taskk.dynmcc.wrkfloww.in.claude.1.q.q1.txt",
    "orchestrate-subagents-at-scale-dynamic-workflows": "orchestre.sb.agnt.fr.dynmc.wrkflow..qq.qq.txt",
    "create-custom-subagents": "createe.cstm.sbb.agntt.q.q.q.q..txt",
    "best-practices-for-prompt-engineering": "bstt.prvticess.fr..lromott.enggiineerringmq.q.q..txt",
    "scale-agentic-coding-across-engineering-org": "hww.too.scalee.agntcc.cdinggacross yourr enggineeri ggorganizationn.q.q.q.txt",
    "running-an-ai-native-engineering-org": "rnning.ai.ntive.enggineer.q.q,.txt",
    "product-management-on-the-ai-exponential": "prdct.mngmnt.on.yhe.ai.expnntiall.q.q...q.txt",
    "best-practices-claude-opus-4-7-with-claude-code": "bst.practicess.fr.using.claude.opus.4.7.1.q.q.q.q.q.q.txt",
    "lessons-prompt-caching-is-everything": "lssonn.fromm.buikdngh.claudee.lromot.cchingg.iss.evryyhngg.q.q.q.q.q.w.ww.txt",
    "how-anthropic-teams-use-claude-code": "hww.anthropicc.usee.claudee.codee.q.q.q .q.q.txt",
    "how-one-seller-rebuilt-team-workflows": "hw.one.antrhopicc.sler.rbuiltt.claude.cde.1.q.q.q.w.q.q.q.1.txt",
    "three-yc-startups-built-with-claude-code": "hww.threee.yc.cmpankess builtttheirr cmpaniess wthh claude code.txt",
    "agent-skills-overview": "agntt.skill.ovrvieww..qq.q.q1.txt",
    "introduction-to-claude-skills": "intrdction.to.claudee.skill.q.q.q.q..q.txt",
    "extend-claude-with-skills": "extendd.claude.wrhh.skill.q.q.q.q.q.q.txt",
    "how-to-create-skills-key-steps": "hww.to.create.skill.keyy.stepp.lmitation.examplee.q.q.q.q.txt",
    "complete-guide-to-building-skills": "cmpletemguide.to.building.skill.fr.claude.q.q.q.q.txt",
    "skills-explained-vs-prompts-projects-mcp-subagents": "skill.explainedd.hww.skill.cmparee.promott.project mcp and sbb agntt.q.q.q.q..txt",
    "building-agents-with-skills": "buildingg.agntt.wthh.skill..equippingg.agntt.frr.specializinggmwrkk.q.q.q..txt",
    "improving-frontend-design-through-skills": "imprvngg frntend dsign through skill.q.q.q.q.txt",
    "improving-skill-creator": "imprvngg skill.creatorr.test.measure.and refine agnt.q.q..txt",
    "skills-for-organizations-partners-ecosystem": "skill.fr.organization.partner.and ecosystemm.q.q.q..txt",
    "lessons-from-building-claude-code-how-we-use-skills": "lssonn.from.buildng.claude.code.hww.usee.skill.q.q.q.q.1.txt",
    "what-is-the-model-context-protocol-docs": "mcp.mdel.cntxt.q.q.q,qq.txt",
    "build-an-mcp-server": "buildd andd mcp srvrrr.q.q.q.w..txt",
    "mcp-tunnels-docs": "mcp.tnnl.1.1.1.q.1.1.q.1.txt",
    "submitting-to-the-connectors-directory": "sbmtrng.to.the.cnnctrr.claude.q.q.,q.txt",
    "observability-for-developers-building-connectors": "obsrvbility.fr.dvlprr.q.q.q....txt",
    "long-context-prompting-for-claude-2-1": "longg.cntxt.prmpting.in.claude.ai.2.1.q.q.q.q.txt",
    "prompt-caching-with-claude": "prmptt.cchingg.wthj.claudee.q.q.q.q..txt",
    "prompt-caching-docs": "prmptt.cchinggmq.q.q.q..txt",
    "context-editing-docs": "cntxtt.edtngg.q.q.q..w.txt",
    "managing-context-on-the-claude-platform": "mngingg cntxtt onthe claude pltfrmm.q.q..q.q.txt",
    "memory-and-context-management-with-sonnet": "mmpryy.andd.cntxtt.mngmntt.wrhh.snnett.q.q.q.4.6.q.q.q.txt",
    "claude-managed-agents-overview-docs": "claude.mnged.agnt.overvieww..qqq.txt",
    "claude-managed-agents-10x-faster": "claudee.mngddd.agntt.10x.fstrr.q..q.q.q.txt",
    "built-in-memory-for-managed-agents": "builtt.in.mmoryy.claude.mngedd.agnt.1.q.q.q.q.q.q.qq.txt",
    "managed-agents-dreaming-outcomes-orchestration": "nww.in.claudee.mngedd.agntss.dreamingg.agntt.outcmess.andd.mltii.agntt.orcjstrationn.q.q.q.q..1.txt",
    "managed-agents-self-hosted-sandboxes-mcp-tunnels": "nww.inn.claudee.mnged.agntt.slff.hstdd.sndbxess..andd.mcp.tnnlssmq.q.q,..txt",
    "managed-agents-schedule-and-vaults": "nw.claude.in.mnged.agnts.q.q.q..txt",
    "generate-better-prompts-in-the-developer-console": "gnrate.btter.prmpt.in.the.dvlprr.cnsole.q.q..w.txt",
    "get-to-production-faster-anthropic-console": "gt.the.prdctionn.fstrr.into uogradee anthropicc.cnsolee.w.w.w..txt",
    "claude-can-now-search-the-web": "claudee.cnn.nww.search.thee.wb.q.q.q.q...txt",
    "introducing-web-search-on-the-anthropic-api": "intedcingg webb.searchh.on.yhee.anthopcc.api.q.q..q.txt",
    "web-search-tool-docs": "wbbb.searchh.toolss.q.q.q..q.txt",
    "introducing-the-analysis-tool": "intrdcing.anlysis.toos.in.claud ai.q.q..txt",
    "new-capabilities-for-building-agents-on-the-api": "neww.capabilitess.frr.buikdngg agntss .on the anthropicc api.q.q..q.txt",
    "turn-ideas-into-ai-powered-apps": "trn.ideass.intoo.ai.pweredd.appss.q.q.w.w.txt",
    "structured-outputs-on-the-claude-platform": "structure output on yhe claude dvlperr pltfrmm..qq.q..q..txt",
    "computer-use-tool-docs": "cmptrr.usee.toolss.q.q.q.q.q.q..txt",
    "best-practices-for-computer-and-browser-use": "bstt prcticess.fr.cmptr.andd.usrr.q.q.q.q.q..1.txt",
    "configure-sandboxed-tools-docs-dup": "cnfgure.snddboxx.tools.q..qq..txt",
    "how-enterprises-are-building-ai-agents-in-2026": "hww.entrprise.buildingg.ai.agntt.in.2p26mq.q.q.qm.txt",
    "how-enterprises-driving-ai-transformation": "hww.entrrprisee aindrvngg frr trnfemation wthh claudee.q..q.q..txt",
    "building-ai-agents-for-the-enterprise": "buildng.ai.agntt.frr.entrprisee.q.q.q.q.q.qq.txt",
    "building-ai-agents-for-startups": "buildingg .ai agntt.frr.strtuppmq.q..q.q.txt",
    "founders-playbook-ai-native-startup": "foundrr.plyybook.buildingg.ai.ntivee.strtupp.q.q.q..q.q.qq.txt",
    "claude-security-by-anthropic": "claude.securityy.byy.anthropicc.q.q.q.q.txt",
    "zero-trust-for-ai-agents": "zroo.trstt.frr.ai.agntt.q.q..q.1.txt",
    "claude-for-the-legal-industry": "claudee.frr.the.lgall.indstryymq.q.q.q.q,.txt",
    "deploying-claude-across-the-legal-industry": "dplyingg.claudw.in.lgall.indsteii.1.1.1.1.1.1.1.1.1.1.1.11.txt",
    "claude-legal-solutions": "claudee.lgall.slutionn.q.q.q.q.q.q.q.txt",
    "get-started-with-claude-cowork": "gtt.strtdd.wrhh.ckaudee.cowork.q.q.q.q.txt",
    "claude-and-your-productivity-platforms": "claude.on.yourr.prdctivityy.pltfrmmm.q.q.q.q.txt",
    "deploying-agentic-ai-across-enterprise-cowork": "dploymgg.agntcc.ai.cross.thee.entrprisee.wth.vlaudee.c.wrk.1.q.q.qq.txt",
    "product-development-in-the-agentic-era": "prdct.dvlpmntt.inmagntcc.eraa.q.q.q.q.qq.txt",
    "whats-new-claude-thinking-partner": "wht.neww.in.claude trning.claude.into your thingkingg prtnerrmq.q.q.q.txt",
    "claude-cowork-product-guide": "claude.co.wrk.prdct.guide.q.q..q..txt",
}


def parse_md(path):
    """Ekstrak metadata + ringkasan dari satu file artikel .md."""
    txt = open(path, encoding="utf-8", errors="replace").read()
    def field(name):
        m = re.search(r"\|\s*" + re.escape(name) + r"\s*\|\s*(.+?)\s*\|", txt)
        return m.group(1).strip() if m else ""
    title_m = re.search(r"^#\s+(.+)$", txt, re.M)
    title = title_m.group(1).strip() if title_m else ""
    source = field("Sumber (Source)").strip("<>")
    cat_title = field("Jenis Sumber")  # placeholder, override below
    kategori = field("Kategori")
    jenis = field("Jenis Sumber")
    tanggal = field("Tanggal Publikasi")
    # ringkasan: blok di bawah "## Ringkasan (Bahasa Indonesia)"
    sm = re.search(r"## Ringkasan \(Bahasa Indonesia\)\s*(.+?)\s*## Kutipan", txt, re.S)
    ringkasan = sm.group(1).strip() if sm else ""
    return {
        "title": title, "source": source, "kategori": kategori,
        "jenis": jenis, "tanggal": tanggal, "ringkasan": ringkasan,
    }


def main():
    os.makedirs(ARCHIVE, exist_ok=True)
    os.makedirs(RAW, exist_ok=True)

    md_files = sorted(f for f in os.listdir(SRC)
                      if f.endswith(".md") and " (2)" not in f)

    entries = []
    for f in md_files:
        slug = f[:-3]
        meta = parse_md(os.path.join(SRC, f))
        cat_id = CAT_TITLE_TO_ID.get(meta["kategori"])
        if not cat_id:
            print("WARN kategori tak dikenal:", meta["kategori"], "->", f)
            continue
        entries.append({"slug": slug, "cat": cat_id, **meta})

    # buat folder kategori + salin .md (path raw diperbaiki) + salin raw .txt
    by_cat = {}
    raw_ok, raw_miss = 0, 0
    for e in entries:
        by_cat.setdefault(e["cat"], []).append(e)
        outdir = os.path.join(ARCHIVE, e["cat"])
        os.makedirs(outdir, exist_ok=True)
        shutil.copyfile(os.path.join(SRC, e["slug"] + ".md"),
                        os.path.join(outdir, e["slug"] + ".md"))
        # salin raw
        rawname = RAW_MAP.get(e["slug"])
        if rawname and os.path.exists(os.path.join(SRC, rawname)):
            shutil.copyfile(os.path.join(SRC, rawname),
                            os.path.join(RAW, e["slug"] + ".txt"))
            raw_ok += 1
        else:
            raw_miss += 1
            e["_raw_missing"] = True

    # index per kategori
    for cat_id in CAT_ORDER:
        items = by_cat.get(cat_id, [])
        items.sort(key=lambda x: (x.get("tanggal") or "0000-00-00", x["slug"]))
        lines = [f"# {cat_id} — {CAT_ID_TO_TITLE[cat_id]}\n",
                 f"> {len(items)} artikel dalam kategori ini.\n",
                 "| # | Judul | Tanggal | Jenis | Sumber |",
                 "|---|---|---|---|---|"]
        for i, e in enumerate(items, 1):
            tgl = e["tanggal"] if e["tanggal"] not in ("", "—") else "—"
            lines.append(
                f"| {i} | [{e['title']}](./{e['slug']}.md) | {tgl} | "
                f"{e['jenis']} | [link]({e['source']}) |")
        open(os.path.join(ARCHIVE, cat_id, "README.md"), "w",
             encoding="utf-8").write("\n".join(lines) + "\n")

    # manifest.json (rekonstruksi penuh)
    manifest = {
        "_meta": {
            "repo": "claude-anthropic-canonical-archive",
            "description": "Arsip kanonik terstruktur dokumentasi & blog resmi ekosistem Claude & Anthropic",
            "language_policy": "Ringkasan Bahasa Indonesia; kutipan asli tetap Bahasa Inggris",
            "doctrine": "PUBLIC-SAFE: file .zip skill & file token/kredensial DIKECUALIKAN.",
            "generated": datetime.date.today().isoformat(),
            "total_articles": len(entries),
        },
        "excluded": {
            "hrmss.agntt.q.q,q1q.txt": "Berisi HF token / kredensial — DIKECUALIKAN demi keamanan",
            "dff.gnspark.officiallyy.gnsparkk.q.q.q.w .w.txt": "Index daftar file upload (bukan artikel) — referensi internal",
            "buultt.boot.sh.builtt.mvp.q.q.,.txt": "Listing bundle/boot internal SparkMind — dikecualikan",
            "*.zip": "Bundle skill internal — dikecualikan dari arsip publik",
        },
        "categories": {cid: CAT_ID_TO_TITLE[cid] for cid in CAT_ORDER},
        "entries": [
            {"slug": e["slug"], "cat": e["cat"], "title": e["title"],
             "date": e["tanggal"] if e["tanggal"] not in ("", "—") else "",
             "source": e["source"], "type": e["jenis"]}
            for e in sorted(entries, key=lambda x: (x["cat"], x.get("tanggal") or "0", x["slug"]))
        ],
    }
    open(os.path.join(ROOT, "_scripts", "manifest.json"), "w",
         encoding="utf-8").write(json.dumps(manifest, ensure_ascii=False, indent=2))

    # INDEX global
    idx = ["# INDEX — Arsip Kanonik Claude & Anthropic\n",
           f"Total **{len(entries)} artikel** dalam **{len(CAT_ORDER)} kategori**. "
           f"Di-generate {datetime.date.today().isoformat()}.\n"]
    for cat_id in CAT_ORDER:
        items = by_cat.get(cat_id, [])
        idx.append(f"\n## {cat_id} — {CAT_ID_TO_TITLE[cat_id]} ({len(items)})\n")
        items.sort(key=lambda x: (x.get("tanggal") or "0000-00-00", x["slug"]))
        for e in items:
            tgl = e["tanggal"] if e["tanggal"] not in ("", "—") else "—"
            idx.append(f"- [{e['title']}](./archive/{cat_id}/{e['slug']}.md) — `{tgl}`")
    open(os.path.join(ROOT, "INDEX.md"), "w", encoding="utf-8").write("\n".join(idx) + "\n")

    print(f"OK: {len(entries)} artikel, {len(by_cat)} kategori. raw_ok={raw_ok} raw_miss={raw_miss}")
    for cat_id in CAT_ORDER:
        print(f"  {cat_id}: {len(by_cat.get(cat_id, []))}")


if __name__ == "__main__":
    main()
