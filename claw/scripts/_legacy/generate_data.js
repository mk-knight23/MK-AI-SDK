const fs = require('fs');

const agents = [
  { name: "OpenClaw", repo: "github.com/openclaw/openclaw", language: "TypeScript", stars: "247K", license: "MIT", category: "Originator", description: "The Originator. 22+ channels, 44K ClawHub skills, SOUL.md config. CVE-2026-25253 (CVSS 8.8)." },
  { name: "NanoClaw", repo: "github.com/qwibitai/nanoclaw", language: "TypeScript", stars: "21.5K", license: "MIT", category: "Security-First", description: "Security-first, container isolation, lightweight (~500-4k lines). Claude-only." },
  { name: "ZeroClaw", repo: "github.com/zeroclaw-labs/zeroclaw", language: "Rust", stars: "26.2K", license: "MIT", category: "Performance", description: "High-performance, swappable components, fast startup. 8.8MB binary." },
  { name: "PicoClaw", repo: "github.com/sipeed/picoclaw", language: "Go", stars: "12K", license: "Unknown", category: "Embedded", description: "Embedded/IoT, <10MB RAM, RISC-V/ARM, $10 hardware. 1s boot." },
  { name: "Moltis", repo: "github.com/moltis-org/moltis", language: "Rust", stars: "2K", license: "MIT", category: "Enterprise", description: "Enterprise-focused, observability, voice, sandboxing. 15 lifecycle hooks." },
  { name: "IronClaw", repo: "github.com/nearai/ironclaw", language: "Rust", stars: "10.2K", license: "Unknown", category: "Zero-Trust", description: "Privacy/zero-trust, WASM sandbox, cryptographic features. AES-256-GCM." },
  { name: "NemoClaw", repo: "github.com/NVIDIA/NemoClaw", language: "TypeScript", stars: "Unknown", license: "Apache 2.0", category: "Enterprise", description: "Jensen Huang GTC keynote. OpenShell runtime + Nemotron models + DGX Spark." },
  { name: "Nanobot", repo: "github.com/HKUDS/nanobot", language: "Python", stars: "26.8K", license: "Unknown", category: "Academic", description: "Lightweight, ML/academic integration, Jupyter support." },
  { name: "NullClaw", repo: "github.com/nullclaw/nullclaw", language: "Zig", stars: "6.4K", license: "MIT", category: "Ultra-Minimalist", description: "Extreme minimalism, ~678KB binary, ~1MB RAM. 50+ providers." },
  { name: "ZeptoClaw", repo: "github.com/zeptoclaw/zeptoclaw", language: "Rust", stars: "1.6K", license: "Unknown", category: "High Security", description: "Ultra-light (~4MB), 7-layer security layers, easy migration." },
  { name: "Moltworker", repo: "github.com/cloudflare/moltworker", language: "JavaScript", stars: "9K", license: "Unknown", category: "Serverless", description: "Serverless on Cloudflare Workers. ~$35/mo billing." },
  { name: "MicroClaw", repo: "github.com/microclaw/microclaw", language: "Rust", stars: "1K", license: "Unknown", category: "Multi-Platform", description: "Multi-platform adapters (strong on Asian/privacy channels 14+)." },
  { name: "OpenFang", repo: "github.com/RightNow-AI/openfang", language: "Rust", stars: "21.5K", license: "Unknown", category: "Agent OS", description: "Agent OS, not just framework. 137K LOC, 14 crates, 1767+ tests." },
  { name: "Spacebot", repo: "github.com/spacebot-ai/spacebot", language: "Rust", stars: "2K", license: "FSL-1.1-ALv2", category: "Multi-Channel", description: "Specialized for simultaneous parallel multi-channel broadcasting." },
  { name: "MiniChou (MiniMax)", repo: "github.com/minimax-ai/agent", language: "Various", stars: "4.5K", license: "Unknown", category: "Commercial", description: "MiniMax model integration. Part of Lobster Fever wave." },
  { name: "AutoClaw (Zhipu)", repo: "github.com/zhipu-ai/autoclaw", language: "Various", stars: "5K", license: "Unknown", category: "Commercial", description: "Zhipu AI. GLM model integration. Zhipu shares surged 13% on launch." },
  { name: "WorkBuddy (Tencent)", repo: "github.com/tencent/workbuddy", language: "Various", stars: "8K", license: "Unknown", category: "Commercial", description: "Tencent Cloud sponsored. WeChat + enterprise integrations." },
  { name: "QClaw", repo: "github.com/tencent-connect/openclaw-qqbot", language: "Various", stars: "Unknown", license: "Unknown", category: "Commercial", description: "Tencent PC Manager." },
  { name: "Doubao-Claw", repo: "github.com/Heartflabrace/Doubao-Claw", language: "Various", stars: "Unknown", license: "Unknown", category: "Commercial", description: "Community Doubao implementation." },
  { name: "Flowly AI", repo: "github.com/flowly-ai/flowly", language: "TypeScript", stars: "250", license: "Unknown", category: "Flow-oriented", description: "Flow-oriented AI assistant framework." },
  { name: "SeaClaw", repo: "github.com/seaclaw/seaclaw", language: "C", stars: "300", license: "Unknown", category: "Edge-focused", description: "C, <2MB binary, <50ms cold start." },
  { name: "zclaw", repo: "github.com/zclaw/zclaw", language: "C", stars: "300", license: "Unknown", category: "IoT automation", description: "888 KiB all-in firmware for ESP32 with GPIO control." },
  { name: "LispClaw", repo: "github.com/lispclaw/lispclaw", language: "Common Lisp", stars: "350", license: "Unknown", category: "Experimental", description: "Common Lisp implementation. Experimental." },
  { name: "FemtoClaw", repo: "github.com/femtoclaw/femtoclaw", language: "Rust", stars: "400", license: "Unknown", category: "Experimental", description: "Rust minimalist - even smaller footprint than NullClaw." },
  { name: "SafeClaw", repo: "github.com/safeclaw/safeclaw", language: "Python", stars: "450", license: "Unknown", category: "Local Safe", description: "Safe text + voice without LLM backend." },
  { name: "Atombot", repo: "github.com/atombot/atombot", language: "Python", stars: "500", license: "Unknown", category: "Multi-provider", description: "~500 LOC core. Multi-provider, local model autodetection." },
  { name: "DroidClaw", repo: "github.com/droidclaw/droidclaw", language: "Go", stars: "600", license: "Unknown", category: "Mobile", description: "PicoClaw fork as native Android app." },
  { name: "HermitClaw", repo: "github.com/hermitclaw/hermitclaw", language: "Python", stars: "700", license: "Unknown", category: "Autonomous", description: "Tiny autonomous AI creature in a folder." },
  { name: "TrinityClaw", repo: "github.com/trinityclaw/trinityclaw", language: "Python", stars: "800", license: "Unknown", category: "Self-hosted", description: "Self-hosted local-only. Web automation, memory, code execution." },
  { name: "BabyClaw", repo: "github.com/babyclaw/babyclaw", language: "JavaScript", stars: "900", license: "Unknown", category: "Telegram", description: "Single-file, built on Claude Agent SDK." },
  { name: "ClawSwarm", repo: "github.com/The-Swarm-Corporation/ClawSwarm", language: "Rust", stars: "1.8K", license: "Unknown", category: "Multi-agent", description: "Lighter OpenClaw, natively multi-agent." },
  { name: "AstrBot", repo: "github.com/AstrBotDevs/AstrBot", language: "Python", stars: "3K", license: "Unknown", category: "Agentic IM", description: "Agentic IM chatbot infra. Broad Chinese platform support." },
  { name: "EasyClaw", repo: "github.com/easyclaw/easyclaw", language: "Various", stars: "3K", license: "Unknown", category: "macOS-native", description: "macOS-native app. No CLI needed." },
  { name: "TinyClaw", repo: "github.com/TinyAGI/tinyclaw", language: "TypeScript", stars: "3.2K", license: "Unknown", category: "Multi-agent", description: "Multi-agent teams, chain execution and fan-out." },
  { name: "MimiClaw", repo: "github.com/sipeed/mimiclaw", language: "C", stars: "3.2K", license: "Unknown", category: "Embedded", description: "Full AI on $5 ESP32-S3. No Linux." },
  { name: "SwarmClaw", repo: "github.com/swarmclawai/swarmclaw", language: "TypeScript", stars: "5K", license: "Unknown", category: "Orchestration layer", description: "Multi-agent orchestration layer on top of OpenClaw + Hermes." },
  { name: "Hermes Agent", repo: "github.com/NousResearch/hermes-agent", language: "Python", stars: "12K", license: "Unknown", category: "Self-improving", description: "Self-improving loop, autonomous skill creation." },
  { name: "ClawX", repo: "github.com/ValueCell-ai/ClawX", language: "Unknown", stars: "Unknown", license: "Unknown", category: "Desktop GUI", description: "Desktop GUI wrapper (macOS/Windows/Linux)." },
  { name: "SubZeroClaw", repo: "Unknown", language: "C", stars: "Unknown", license: "Unknown", category: "Embedded", description: "Skill-driven for edge hardware." },
  { name: "AngelClaw", repo: "Unknown", language: "Python", stars: "Unknown", license: "Unknown", category: "Academic", description: "Research concept implementation." },
  { name: "SupaClaw", repo: "Unknown", language: "TypeScript", stars: "Unknown", license: "Unknown", category: "Database-backed", description: "Supabase-based." },
  { name: "Pickle-Bot", repo: "Unknown", language: "Python", stars: "Unknown", license: "Unknown", category: "Self-hosted", description: "Lightweight self-hosted." },
  { name: "OpenCrabs", repo: "Unknown", language: "Unknown", stars: "Unknown", license: "Unknown", category: "Multi-channel", description: "Multi-channel, self-improving." },
  { name: "Clawlet", repo: "Unknown", language: "Python", stars: "Unknown", license: "Unknown", category: "Quick Setup", description: "Simple 2-minute setup." }
];

fs.writeFileSync('data/all_claws.json', JSON.stringify(agents, null, 2));

const escapeCSV = (str) => {
  if (str.includes(',') || str.includes('"')) {
    return \`"\${str.replace(/"/g, '""')}"\`;
  }
  return str;
};

const header = Object.keys(agents[0]).map(k => k.charAt(0).toUpperCase() + k.slice(1)).join(',');
const rows = agents.map(a => Object.values(a).map(escapeCSV).join(',')).join('\\n');
fs.writeFileSync('data/all_claws.csv', header + '\\n' + rows);

console.log("Data generated successfully.");
