import json
import csv

new_entries = [
  {
    "name": "mem0",
    "repo": "github.com/mem0ai/mem0",
    "language": "Unknown",
    "stars": "Unknown",
    "license": "Unknown",
    "category": "Infrastructure & Platform",
    "description": "Memory layer for personalized AI assistants."
  },
  {
    "name": "Prismer",
    "repo": "github.com/Prismer-AI/Prismer",
    "language": "Unknown",
    "stars": "Unknown",
    "license": "Unknown",
    "category": "Infrastructure & Platform",
    "description": "Research-native product for academic workflows."
  },
  {
    "name": "n8n",
    "repo": "github.com/n8n-io/n8n",
    "language": "Unknown",
    "stars": "Unknown",
    "license": "Unknown",
    "category": "Infrastructure & Platform",
    "description": "Automation platform with AI/integration support."
  },
  {
    "name": "LangBot",
    "repo": "github.com/langbot-app/LangBot",
    "language": "Unknown",
    "stars": "Unknown",
    "license": "Unknown",
    "category": "Channel Plugins",
    "description": "Discord, Slack, Telegram, WeChat, Feishu, DingTalk, QQ."
  },
  {
    "name": "openclaw-china",
    "repo": "github.com/BytePioneer-AI/openclaw-china",
    "language": "Unknown",
    "stars": "Unknown",
    "license": "Unknown",
    "category": "Channel Plugins",
    "description": "Feishu, DingTalk, QQ, WeCom, WeChat bundle."
  },
  {
    "name": "dingtalk-connector",
    "repo": "github.com/DingTalk-Real-AI/dingtalk-openclaw-connector",
    "language": "Unknown",
    "stars": "Unknown",
    "license": "Unknown",
    "category": "Channel Plugins",
    "description": "DingTalk with AI Cards, streaming."
  },
  {
    "name": "openclaw-wechat",
    "repo": "github.com/freestylefly/openclaw-wechat",
    "language": "Unknown",
    "stars": "Unknown",
    "license": "Unknown",
    "category": "Channel Plugins",
    "description": "WeChat integration."
  },
  {
    "name": "openclaw-lark",
    "repo": "github.com/larksuite/openclaw-lark",
    "language": "Unknown",
    "stars": "Unknown",
    "license": "Unknown",
    "category": "Channel Plugins",
    "description": "Lark/Feishu official plugin."
  },
  {
    "name": "openclaw-qqbot",
    "repo": "github.com/tencent-connect/openclaw-qqbot",
    "language": "Unknown",
    "stars": "Unknown",
    "license": "Unknown",
    "category": "Channel Plugins",
    "description": "QQ Bot private/group chat."
  },
  {
    "name": "kakao-talkchannel",
    "repo": "github.com/kakao-bart-lee/openclaw-kakao-talkchannel-plugin",
    "language": "Unknown",
    "stars": "Unknown",
    "license": "Unknown",
    "category": "Channel Plugins",
    "description": "KakaoTalk (South Korea)."
  },
  {
    "name": "openclaw-meshtastic",
    "repo": "github.com/Seeed-Solution/openclaw-meshtastic",
    "language": "Unknown",
    "stars": "Unknown",
    "license": "Unknown",
    "category": "Channel Plugins",
    "description": "LoRa mesh networks (off-grid)."
  },
  {
    "name": "openclaw-simplex",
    "repo": "github.com/dangoldbj/openclaw-simplex",
    "language": "Unknown",
    "stars": "Unknown",
    "license": "Unknown",
    "category": "Channel Plugins",
    "description": "SimpleX (privacy-first, local CLI)."
  },
  {
    "name": "skills-security",
    "repo": "github.com/UseAI-pro/openclaw-skills-security",
    "language": "Unknown",
    "stars": "Unknown",
    "license": "Unknown",
    "category": "Security-Focused",
    "description": "Credential leak scanning, supply-chain attack detection."
  }
]

with open('data/all_claws.json', 'r') as f:
    data = json.load(f)

# Append if not exists
existing_names = {item['name'] for item in data}
for entry in new_entries:
    if entry['name'] not in existing_names:
        data.append(entry)

with open('data/all_claws.json', 'w') as f:
    json.dump(data, f, indent=2)

with open('data/all_claws.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=["name", "repo", "language", "stars", "license", "category", "description"])
    writer.writerow({
        "name": "Name", "repo": "Repo", "language": "Language", 
        "stars": "Stars", "license": "License", "category": "Category", "description": "Description"
    })
    for item in data:
        writer.writerow(item)

print("Updated data successfully")
