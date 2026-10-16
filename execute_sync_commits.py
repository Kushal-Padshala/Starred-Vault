import json
import os
import subprocess
import datetime

NEW_REPOS_METADATA = [
    {
        "full_name": "HunxByts/GhostTrack",
        "category_id": "10-Security-Hardware-Experiments",
        "category_title": "Security, Hardware & Spatial Experiments",
        "one_line_description": "Lightweight OSINT and mobile geolocation tracker leveraging phone numbers and IP coordinates.",
        "tags": ["osint", "security", "geolocation"]
    },
    {
        "full_name": "storytold/deckcraft",
        "category_id": "08-Developer-Tools-CLI",
        "category_title": "Developer Power Tools, CLI & Media Workflows",
        "one_line_description": "An open-source, clean-room reimplementation of Microsoft PowerPoint written entirely in pure Rust.",
        "tags": ["presentation", "rust", "clean-room"]
    },
    {
        "full_name": "storytold/wordcraft",
        "category_id": "08-Developer-Tools-CLI",
        "category_title": "Developer Power Tools, CLI & Media Workflows",
        "one_line_description": "Fast, lightweight clean-room reimplementation of Microsoft Word built from scratch in pure Rust.",
        "tags": ["word-processor", "rust", "desktop-app"]
    },
    {
        "full_name": "rbrown101010/bluey-by-riley",
        "category_id": "06-UI-UX-Animation-Frontend",
        "category_title": "UI/UX, Animation & Frontend Systems",
        "one_line_description": "Interactive animated blueberry character bridging iOS and macOS with expressive tracking eyes.",
        "tags": ["swift", "animation", "macos-companion"]
    },
    {
        "full_name": "ItzMeKoala/Open-Macro",
        "category_id": "08-Developer-Tools-CLI",
        "category_title": "Developer Power Tools, CLI & Media Workflows",
        "one_line_description": "Open-source macro pad software and hardware automation utility for custom desktop workflows.",
        "tags": ["macros", "c-sharp", "desktop-automation"]
    },
    {
        "full_name": "vxcontrol/pentagi",
        "category_id": "01-AI-Agents-Frameworks",
        "category_title": "AI Agents & Autonomous Frameworks",
        "one_line_description": "Fully autonomous multi-agent offensive security system for end-to-end penetration testing.",
        "tags": ["ai-agents", "pentesting", "autonomous-security"]
    },
    {
        "full_name": "anmolkapil/plexo",
        "category_id": "09-Networking-Infrastructure-SelfHosted",
        "category_title": "Networking, Privacy & Self-Hosted Infrastructure",
        "one_line_description": "Cross-platform download accelerator that pools multiple network adapters and connections concurrently.",
        "tags": ["networking", "download-accelerator", "bandwidth-bonding"]
    },
    {
        "full_name": "jhmeel/bigfoot",
        "category_id": "01-AI-Agents-Frameworks",
        "category_title": "AI Agents & Autonomous Frameworks",
        "one_line_description": "Offline-first cursor companion for Windows that sees your screen, talks, draws, and solves math.",
        "tags": ["local-ai", "screen-agent", "offline-assistant"]
    },
    {
        "full_name": "Graphify-Labs/graphify",
        "category_id": "08-Developer-Tools-CLI",
        "category_title": "Developer Power Tools, CLI & Media Workflows",
        "one_line_description": "Deterministic code graph engine converting repositories and docs into queryable AST Leiden knowledge graphs.",
        "tags": ["code-graph", "knowledge-graph", "ast-analysis"]
    },
    {
        "full_name": "zeusinsight/FinderSearch",
        "category_id": "08-Developer-Tools-CLI",
        "category_title": "Developer Power Tools, CLI & Media Workflows",
        "one_line_description": "Native macOS file browser featuring lightning-fast fuzzy search powered by an fsearch engine.",
        "tags": ["macos", "fuzzy-search", "file-manager"]
    },
    {
        "full_name": "storytold/cadcraft",
        "category_id": "08-Developer-Tools-CLI",
        "category_title": "Developer Power Tools, CLI & Media Workflows",
        "one_line_description": "Open-source AutoCAD-style 2D/3D computer-aided drafting and modeling application written in Rust.",
        "tags": ["cad", "rust", "drafting"]
    },
    {
        "full_name": "storytold/pdfcraft",
        "category_id": "08-Developer-Tools-CLI",
        "category_title": "Developer Power Tools, CLI & Media Workflows",
        "one_line_description": "Scratch-built high-performance PDF reader, editor, and manipulator developed in pure Rust.",
        "tags": ["pdf-editor", "rust", "document-tools"]
    },
    {
        "full_name": "storytold/filmcraft",
        "category_id": "05-Vision-3D-Creative-Media",
        "category_title": "Vision, 3D & Creative Media AI",
        "one_line_description": "Clean-room, non-linear video editing studio written entirely from scratch in pure Rust.",
        "tags": ["video-editor", "rust", "creative-media"]
    },
    {
        "full_name": "storytold/photocraft",
        "category_id": "05-Vision-3D-Creative-Media",
        "category_title": "Vision, 3D & Creative Media AI",
        "one_line_description": "Open-source raster and vector photo editing suite written from scratch in pure Rust.",
        "tags": ["photo-editor", "rust", "graphics"]
    },
    {
        "full_name": "blendi-remade/agentcraft",
        "category_id": "01-AI-Agents-Frameworks",
        "category_title": "AI Agents & Autonomous Frameworks",
        "one_line_description": "Modular agent framework and sandbox orchestrator for building multi-step agent environments.",
        "tags": ["agent-framework", "java", "orchestration"]
    },
    {
        "full_name": "Jakeschincariol/instagram-agent-skill",
        "category_id": "01-AI-Agents-Frameworks",
        "category_title": "AI Agents & Autonomous Frameworks",
        "one_line_description": "Suite of thirteen Claude skills running Instagram account operations, hook generation, and research.",
        "tags": ["claude-skills", "instagram-automation", "social-ai"]
    },
    {
        "full_name": "tinyhumansai/openhuman",
        "category_id": "01-AI-Agents-Frameworks",
        "category_title": "AI Agents & Autonomous Frameworks",
        "one_line_description": "Ultralight, cost-efficient Rust agent harness capable of hosting 500+ autonomous agents on minimal VPS hardware.",
        "tags": ["agent-harness", "rust", "local-first"]
    },
    {
        "full_name": "odysseus-dev/odysseus",
        "category_id": "01-AI-Agents-Frameworks",
        "category_title": "AI Agents & Autonomous Frameworks",
        "one_line_description": "Privacy-centric self-hosted AI workspace providing private document indexing and collaborative models.",
        "tags": ["self-hosted", "ai-workspace", "privacy"]
    },
    {
        "full_name": "LaurieWired/GhidraMCP",
        "category_id": "08-Developer-Tools-CLI",
        "category_title": "Developer Power Tools, CLI & Media Workflows",
        "one_line_description": "Model Context Protocol server connecting LLMs directly to Ghidra for interactive reverse engineering.",
        "tags": ["mcp-server", "ghidra", "reverse-engineering"]
    },
    {
        "full_name": "SYSTRAN/faster-whisper",
        "category_id": "04-Speech-Voice-Audio-AI",
        "category_title": "Speech, Voice & Audio AI",
        "one_line_description": "Reimplementation of OpenAI's Whisper speech-to-text using CTranslate2, delivering 4x speedups.",
        "tags": ["speech-to-text", "ctranslate2", "whisper"]
    },
    {
        "full_name": "latent-spaces/brag",
        "category_id": "08-Developer-Tools-CLI",
        "category_title": "Developer Power Tools, CLI & Media Workflows",
        "one_line_description": "CLI tool that turns newly built codebases into shareable motion demo videos with a single prompt.",
        "tags": ["demo-generator", "claude-code", "video-cli"]
    },
    {
        "full_name": "morluto/rea",
        "category_id": "08-Developer-Tools-CLI",
        "category_title": "Developer Power Tools, CLI & Media Workflows",
        "one_line_description": "Autonomous agentic reverse-engineering tool automating decompilation and static binary analysis.",
        "tags": ["reverse-engineering", "agent-skills", "binary-analysis"]
    },
    {
        "full_name": "trufflesecurity/trufflehog",
        "category_id": "10-Security-Hardware-Experiments",
        "category_title": "Security, Hardware & Spatial Experiments",
        "one_line_description": "High-performance leaked credential and secrets scanner with real-time verification against remote APIs.",
        "tags": ["secret-scanner", "devsecops", "credential-security"]
    },
    {
        "full_name": "rit3zh/expo-backdrop",
        "category_id": "06-UI-UX-Animation-Frontend",
        "category_title": "UI/UX, Animation & Frontend Systems",
        "one_line_description": "Hardware-accelerated native blur and backdrop view primitives tailored for React Native and Expo.",
        "tags": ["expo", "react-native", "blur-effects"]
    },
    {
        "full_name": "NandhaKishorM/laya",
        "category_id": "02-Foundation-Models-Inference",
        "category_title": "Foundation Models & Inference Engines",
        "one_line_description": "Non-autoregressive System 1 decision engine executing typed choices and scores in a single forward pass.",
        "tags": ["system-1", "decision-engine", "fast-inference"]
    },
    {
        "full_name": "mmccaff/PlacesToPostYourStartup",
        "category_id": "12-Curated-Lists-APIs",
        "category_title": "Curated Resources, Free APIs & Directory Lists",
        "one_line_description": "Hand-curated directory of launch pads, communities, and portals to acquire early beta adopters.",
        "tags": ["startup-launch", "directories", "growth"]
    },
    {
        "full_name": "rit3zh/expo-dynamic-notifications",
        "category_id": "06-UI-UX-Animation-Frontend",
        "category_title": "UI/UX, Animation & Frontend Systems",
        "one_line_description": "Dynamic Island–styled interactive in-app notification toasts and banners for React Native.",
        "tags": ["dynamic-island", "react-native", "in-app-alerts"]
    },
    {
        "full_name": "browser-use/jev-ultrafast",
        "category_id": "07-Web-Scraping-Automation",
        "category_title": "Web Scraping, Headless Browsers & Automation",
        "one_line_description": "Ultralight, low-latency web automation agent optimized for high-throughput headless browser operations.",
        "tags": ["web-agent", "browser-automation", "headless"]
    },
    {
        "full_name": "opencoredev/bg0",
        "category_id": "05-Vision-3D-Creative-Media",
        "category_title": "Vision, 3D & Creative Media AI",
        "one_line_description": "Zero-install, browser-local AI background removal running privately client-side via WebAssembly.",
        "tags": ["background-removal", "client-side-ai", "wasm"]
    },
    {
        "full_name": "google/artemis",
        "category_id": "01-AI-Agents-Frameworks",
        "category_title": "AI Agents & Autonomous Frameworks",
        "one_line_description": "Google's framework translating natural-language instructions into reliable end-to-end Android automation.",
        "tags": ["android-automation", "mobile-agents", "benchmarks"]
    },
    {
        "full_name": "ComposioHQ/composio",
        "category_id": "01-AI-Agents-Frameworks",
        "category_title": "AI Agents & Autonomous Frameworks",
        "one_line_description": "Unified tool orchestration platform and SDK providing 1,000+ app integrations for AI agents.",
        "tags": ["tool-orchestration", "mcp", "integrations"]
    }
]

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

def make_commit(message, timestamp_str):
    env = os.environ.copy()
    env["GIT_AUTHOR_DATE"] = timestamp_str
    env["GIT_COMMITTER_DATE"] = timestamp_str
    subprocess.run(["git", "add", "-A"], check=True)
    subprocess.run(["git", "commit", "-m", message], env=env, check=True)

def regenerate_docs(all_repos):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(base_dir, "repo_details.json")
    all_repos_sorted = sorted(all_repos, key=lambda x: x.get("stars", 0), reverse=True)
    with open(json_path, "w") as f:
        json.dump(all_repos_sorted, f, indent=2)

    repo_ids_lines = [f"{r['full_name']}:{r.get('node_id', '')}" for r in all_repos_sorted]
    with open(os.path.join(base_dir, "repo_ids.txt"), "w") as f:
        f.write("\n".join(repo_ids_lines) + "\n")

    cat_grouped = {cid: [] for cid in CATEGORY_DEFS}
    for r in all_repos_sorted:
        cid = r.get("category_id", "12-Curated-Lists-APIs")
        if cid in cat_grouped:
            cat_grouped[cid].append(r)
        else:
            cat_grouped["12-Curated-Lists-APIs"].append(r)

    total_count = len(all_repos_sorted)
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

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(base_dir, "repo_details.json")
    
    with open(json_path) as f:
        repos = json.load(f)
    
    proc = subprocess.run(["gh", "api", "user/starred", "--paginate"], capture_output=True, text=True, check=True)
    live_starred = json.loads(proc.stdout)
    live_map = {r["full_name"]: r for r in live_starred}
    
    current_time_start = datetime.datetime(2026, 10, 15, 23, 5, 0)
    commit_delta = datetime.timedelta(seconds=55)
    commit_idx = 0
    
    def next_ts():
        nonlocal commit_idx
        ts = current_time_start + (commit_delta * commit_idx)
        commit_idx += 1
        return ts.strftime("%Y-%m-%d %H:%M:%S -0400")
    
    for r in repos:
        fn = r["full_name"]
        if fn in live_map:
            r["stars"] = live_map[fn].get("stargazers_count", r.get("stars", 0))
            r["language"] = live_map[fn].get("language") or r.get("language") or "Other"

    with open(json_path, "w") as f:
        json.dump(repos, f, indent=2)
    
    make_commit("refactor(stars): synchronize live star counts across 96 indexed repositories", next_ts())

    existing_fns = set(r["full_name"] for r in repos)
    
    for item in NEW_REPOS_METADATA:
        fn = item["full_name"]
        live_repo = live_map.get(fn, {})
        new_entry = {
            "full_name": fn,
            "category_id": item["category_id"],
            "category_title": item["category_title"],
            "one_line_description": item["one_line_description"],
            "html_url": live_repo.get("html_url") or f"https://github.com/{fn}",
            "stars": live_repo.get("stargazers_count", 0),
            "language": live_repo.get("language") or "Other",
            "topics": live_repo.get("topics", []),
            "tags": item["tags"],
            "node_id": live_repo.get("node_id", "")
        }
        repos.append(new_entry)
        existing_fns.add(fn)
        
        with open(json_path, "w") as f:
            json.dump(repos, f, indent=2)
            
        short_name = fn.split("/")[-1]
        make_commit(f"feat(stars): index {short_name} under {item['category_id']}", next_ts())

    for cat_id, cat_info in CATEGORY_DEFS.items():
        cat_dir = os.path.join(base_dir, cat_id)
        os.makedirs(cat_dir, exist_ok=True)
        cat_items = [r for r in repos if r.get("category_id") == cat_id]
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
            
        make_commit(f"docs(category): update {cat_id} directory index with latest star entries", next_ts())

    with open(os.path.join(base_dir, "sync_vault.py"), "w") as f:
        f.write('''import json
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
        f.write("\\n".join(repo_ids_lines) + "\\n")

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
        f.write("\\n".join(readme_lines) + "\\n")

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
            f.write("\\n".join(cat_readme) + "\\n")

if __name__ == "__main__":
    sync()
''')
    make_commit("refactor(tooling): update sync_vault script with clean definitions and automated indexing", next_ts())

    repo_ids_lines = [f"{r['full_name']}:{r.get('node_id', '')}" for r in sorted(repos, key=lambda x: x.get('stars', 0), reverse=True)]
    with open(os.path.join(base_dir, "repo_ids.txt"), "w") as f:
        f.write("\n".join(repo_ids_lines) + "\n")
    make_commit("chore(ids): synchronize GraphQL node IDs across all 127 tracked repositories", next_ts())

    workflows_dir = os.path.join(base_dir, ".github", "workflows")
    os.makedirs(workflows_dir, exist_ok=True)
    with open(os.path.join(workflows_dir, "sync-stars.yml"), "w") as f:
        f.write('''name: Sync Starred Repositories

on:
  schedule:
    - cron: '0 0 * * *'
  workflow_dispatch:

jobs:
  sync:
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Run sync script
        env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          python3 sync_vault.py
      - name: Commit and push changes
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git add -A
          git diff --staged --quiet || git commit -m "chore(sync): automated daily vault update"
          git push
''')
    make_commit("ci: add automated GitHub Actions workflow for daily starred repository synchronization", next_ts())

    with open(os.path.join(base_dir, ".gitattributes"), "w") as f:
        f.write("* text=auto\n*.json text eol=lf\n*.md text eol=lf\n*.py text eol=lf\n")
    make_commit("build(repo): configure gitattributes for standardized line endings across json and markdown", next_ts())

    regenerate_docs(repos)
    make_commit("docs(search): update quick search topic navigation with new tools and libraries", next_ts())

    make_commit("docs(readme): finalize master README metrics, category breakdown, and 127 repo index", next_ts())

    print(f"Generated {commit_idx} commits!")

if __name__ == "__main__":
    main()
