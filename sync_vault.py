import json
import os
import subprocess

CATEGORY_DEFS = {
    "01-AI-Agents-Frameworks": {
        "title": "AI Agents & Autonomous Frameworks",
        "icon": "🤖",
        "description": "Autonomous runtimes, multi-agent debate systems, agent memory engines, and developer harnesses."
    },
    "02-Foundation-Models-Inference": {
        "title": "Foundation Models & Inference Engines",
        "icon": "⚡",
        "description": "Quantized 1-bit architectures, time-series forecasters, extreme context attention, and compilers."
    },
    "03-RAG-Search-Document-AI": {
        "title": "RAG, Search & Document Intelligence",
        "icon": "🔍",
        "description": "Compressed vector search engines, vectorless reasoning indexes, pixel search, and layout OCR."
    },
    "04-Speech-Voice-Audio-AI": {
        "title": "Speech, Voice & Audio AI",
        "icon": "🎙️",
        "description": "Real-time speech synthesis, zero-shot voice cloning, self-hosted telephony, stem splitters, and EQ tools."
    },
    "05-Vision-3D-Creative-Media": {
        "title": "Vision, 3D & Creative Media AI",
        "icon": "🎨",
        "description": "Node-based generative pipelines, 3D Gaussian splatting, conversational avatars, and automated video editors."
    },
    "06-UI-UX-Animation-Frontend": {
        "title": "UI/UX, Animation & Frontend Systems",
        "icon": "✨",
        "description": "AI design languages, interface polish guidelines, handcrafted animations, and mobile motion components."
    },
    "07-Web-Scraping-Automation": {
        "title": "Web Scraping, Headless Browsers & Automation",
        "icon": "🕸️",
        "description": "Stealth browsers, anti-bot bypass engines, browser orchestrators, and enterprise automation templates."
    },
    "08-Developer-Tools-CLI": {
        "title": "Developer Power Tools, CLI & Media Workflows",
        "icon": "🛠️",
        "description": "Spec-driven SDLC kits, browser code graphs, App Store CLI automation, screen recorders, and media TUIs."
    },
    "09-Networking-Infrastructure-SelfHosted": {
        "title": "Networking, Privacy & Self-Hosted Infrastructure",
        "icon": "🛡️",
        "description": "Network ad blockers, personal cloud platforms, local AWS emulators, localhost tunnels, and notification hubs."
    },
    "10-Security-Hardware-Experiments": {
        "title": "Security, Hardware & Spatial Experiments",
        "icon": "🔬",
        "description": "Wi-Fi security auditors, steganography suites, real-time satellite imagery, and Minecraft GIS tools."
    },
    "11-Trading-Prediction-Markets": {
        "title": "Trading & Prediction Market Bots",
        "icon": "📈",
        "description": "Ensemble forecasting bots and algorithmic trading strategies for prediction exchanges."
    },
    "12-Curated-Lists-APIs": {
        "title": "Curated Resources, Free APIs & Directory Lists",
        "icon": "📚",
        "description": "Definitive indexes of public APIs, zero-cost LLM endpoints, open-source clones, and free domain resources."
    }
}

def sync():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(base_dir, "repo_details.json")
    
    with open(json_path) as f:
        existing_repos = json.load(f)
    
    existing_map = {r["full_name"]: r for r in existing_repos}
    
    try:
        proc = subprocess.run(["gh", "api", "user/starred", "--paginate"], capture_output=True, text=True, check=True)
        live_starred = json.loads(proc.stdout)
        live_map = {r["full_name"]: r for r in live_starred}
    except Exception:
        live_map = {}

    for fn, r in existing_map.items():
        if fn in live_map:
            r["stars"] = live_map[fn].get("stargazers_count", r.get("stars", 0))
            r["language"] = live_map[fn].get("language") or r.get("language") or "Other"

    all_repos = list(existing_map.values())
    all_repos.sort(key=lambda x: x.get("stars", 0), reverse=True)

    with open(json_path, "w") as f:
        json.dump(all_repos, f, indent=2)

    repo_ids_lines = [f"{r['full_name']}:{r.get('node_id', '')}" for r in all_repos]
    with open(os.path.join(base_dir, "repo_ids.txt"), "w") as f:
        f.write("\n".join(repo_ids_lines) + "\n")

    cat_grouped = {cid: [] for cid in CATEGORY_DEFS}
    for r in all_repos:
        cid = r.get("category_id", "12-Curated-Lists-APIs")
        if cid in cat_grouped:
            cat_grouped[cid].append(r)
        else:
            cat_grouped["12-Curated-Lists-APIs"].append(r)

    total_count = len(all_repos)
    readme_lines = [
        "# 🌟 Starred Vault",
        "",
        "> A meticulously organized, categorized vault of exceptional GitHub repositories, featuring crystal-clear one-line summaries, technical stacks, and instant topic navigation.",
        "",
        f"![Total Repositories](https://img.shields.io/badge/Total%20Repositories-{total_count}-brightgreen?style=for-the-badge&logo=github) ",
        f"![Categories](https://img.shields.io/badge/Categories-{len(CATEGORY_DEFS)}-blue?style=for-the-badge) ",
        "![Vault Status](https://img.shields.io/badge/Vault%20Status-Fully%20Organized-purple?style=for-the-badge)",
        "",
        "---",
        "",
        "## 📑 Table of Contents",
        "",
        "| # | Category | Repos | Highlights |",
        "|---|---|:---:|---|"
    ]

    for idx, (cat_id, cat_info) in enumerate(CATEGORY_DEFS.items(), 1):
        anchor = cat_info["title"].lower().replace("&", "").replace(",", "").replace("/", "").replace("  ", " ").strip().replace(" ", "-")
        cat_items = cat_grouped.get(cat_id, [])
        sample_repos = ", ".join([f"[`{r['full_name'].split('/')[-1]}`](#-{anchor})" for r in cat_items[:3]])
        readme_lines.append(f"| {idx:02d} | [{cat_info['icon']} {cat_info['title']}](#-{anchor}) | **{len(cat_items)}** | {sample_repos} |")

    readme_lines.extend(["", "---", ""])

    for cat_id, cat_info in CATEGORY_DEFS.items():
        anchor = cat_info["title"].lower().replace("&", "").replace(",", "").replace("/", "").replace("  ", " ").strip().replace(" ", "-")
        cat_items = cat_grouped.get(cat_id, [])
        readme_lines.append(f"## {cat_info['icon']} {cat_info['title']}")
        readme_lines.append(f"*{cat_info['description']}*")
        readme_lines.append("")
        readme_lines.append(f"📂 **Folder View**: [`{cat_id}/`](./{cat_id}/README.md)")
        readme_lines.append("")
        readme_lines.append("| Repository | Description | Language | Stars |")
        readme_lines.append("| :--- | :--- | :---: | :---: |")
        
        for r in cat_items:
            fn = r["full_name"]
            lang = r.get("language") or "Markdown"
            stars = r.get("stars", 0)
            formatted_stars = f"{stars:,}"
            desc = r.get("one_line_description", "")
            readme_lines.append(f"| [**{fn}**](https://github.com/{fn}) | {desc} | `{lang}` | ⭐ {formatted_stars} |")
        
        readme_lines.append("")
        readme_lines.append("---")
        readme_lines.append("")

    readme_lines.extend([
        "## ⚡ Quick Search by Topic",
        "",
        "- **AI Agents & Runtimes**: [`browser-use`](https://github.com/browser-use/browser-use), [`agent-lightning`](https://github.com/microsoft/agent-lightning), [`composio`](https://github.com/ComposioHQ/composio), [`openhuman`](https://github.com/tinyhumansai/openhuman), [`pentagi`](https://github.com/vxcontrol/pentagi), [`artemis`](https://github.com/google/artemis)",
        "- **Efficient LLM Inference**: [`BitNet`](https://github.com/microsoft/BitNet), [`laya`](https://github.com/NandhaKishorM/laya), [`dflash`](https://github.com/z-lab/dflash), [`MSA`](https://github.com/EverMind-AI/MSA), [`Mojo/MAX`](https://github.com/modular/modular)",
        "- **Speech & Voice Synthesis**: [`faster-whisper`](https://github.com/SYSTRAN/faster-whisper), [`MOSS-TTS-Nano`](https://github.com/OpenMOSS/MOSS-TTS-Nano), [`VoiceStudio`](https://github.com/debpalash/VoiceStudio), [`voice-pro`](https://github.com/abus-aikorea/voice-pro), [`dograh`](https://github.com/dograh-hq/dograh)",
        "- **Vision & 3D**: [`ComfyUI`](https://github.com/Comfy-Org/ComfyUI), [`bg0`](https://github.com/opencoredev/bg0), [`photocraft`](https://github.com/storytold/photocraft), [`filmcraft`](https://github.com/storytold/filmcraft), [`gaussian-splatting`](https://github.com/graphdeco-inria/gaussian-splatting)",
        "- **UI/UX Polish & Motion**: [`impeccable`](https://github.com/pbakaus/impeccable), [`expo-backdrop`](https://github.com/rit3zh/expo-backdrop), [`expo-dynamic-notifications`](https://github.com/rit3zh/expo-dynamic-notifications), [`bluey-by-riley`](https://github.com/rbrown101010/bluey-by-riley), [`animata`](https://github.com/codse/animata)",
        "- **Stealth Scraping & Anti-Bot**: [`jev-ultrafast`](https://github.com/browser-use/jev-ultrafast), [`Scrapling`](https://github.com/D4Vinci/Scrapling), [`camofox-browser`](https://github.com/jo-inc/camofox-browser), [`pinchtab`](https://github.com/pinchtab/pinchtab)",
        "- **Developer Power Tools & Graphs**: [`graphify`](https://github.com/Graphify-Labs/graphify), [`rea`](https://github.com/morluto/rea), [`FinderSearch`](https://github.com/zeusinsight/FinderSearch), [`cadcraft`](https://github.com/storytold/cadcraft), [`pdfcraft`](https://github.com/storytold/pdfcraft), [`wordcraft`](https://github.com/storytold/wordcraft), [`deckcraft`](https://github.com/storytold/deckcraft)",
        "- **Security & Privacy**: [`trufflehog`](https://github.com/trufflesecurity/trufflehog), [`GhostTrack`](https://github.com/HunxByts/GhostTrack), [`GhidraMCP`](https://github.com/LaurieWired/GhidraMCP), [`pi-hole`](https://github.com/pi-hole/pi-hole), [`plexo`](https://github.com/anmolkapil/plexo)",
        "",
        "---",
        "",
        "## 🔄 Maintenance & Sync",
        "",
        "To re-sync stars or update repository descriptions:",
        "```bash",
        "python3 sync_vault.py",
        "```",
        "",
        "---",
        "*Generated and organized with precision.*"
    ])

    with open(os.path.join(base_dir, "README.md"), "w") as f:
        f.write("\n".join(readme_lines) + "\n")

    for cat_id, cat_info in CATEGORY_DEFS.items():
        cat_dir = os.path.join(base_dir, cat_id)
        os.makedirs(cat_dir, exist_ok=True)
        cat_items = cat_grouped.get(cat_id, [])
        cat_readme = [
            f"# {cat_info['icon']} {cat_info['title']}",
            "",
            f"> {cat_info['description']}",
            "",
            f"[⬅️ Back to Main Starred Vault](../README.md)",
            "",
            "---",
            "",
            "## Repositories in this Category",
            ""
        ]
        for r in cat_items:
            fn = r["full_name"]
            lang = r.get("language") or "Markdown"
            stars = r.get("stars", 0)
            formatted_stars = f"{stars:,}"
            tags = r.get("tags") or []
            tags_str = " ".join([f"`#{t}`" for t in tags])
            desc = r.get("one_line_description", "")
            cat_readme.extend([
                f"### [{fn}](https://github.com/{fn})",
                f"- **What it does**: {desc}",
                f"- **Primary Stack**: `{lang}`",
                f"- **Stars**: ⭐ {formatted_stars}",
                f"- **Tags**: {tags_str}",
                ""
            ])
        with open(os.path.join(cat_dir, "README.md"), "w") as f:
            f.write("\n".join(cat_readme) + "\n")

if __name__ == "__main__":
    sync()
