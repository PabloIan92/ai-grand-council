#!/usr/bin/env python3
"""
AI Grand Council: Multi-Model Deliberative Summit Orchestrator
Author: Pablo Ian (PabloIan92) & Antigravity
License: MIT
"""

import sys
import os
import json
import argparse
import subprocess
import urllib.request
import urllib.error
from typing import List, Dict, Any, Optional

# Ensure UTF-8 output across all operating systems
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from config import get_provider_credentials

CANONICAL_ROLES = {
    "logician": {
        "name": "The Logician",
        "default_model": "deepseek-chat",
        "provider": "deepseek",
        "system_prompt": "You are a master mathematical game designer and systems logician. You hate blind chance, random guessing, and artificial padding. You love pure deterministic strategy, forward planning, and elegant symmetry."
    },
    "physicist": {
        "name": "The Physicist",
        "default_model": "nvidia/llama-3.1-nemotron-70b-instruct",
        "provider": "nvidia",
        "system_prompt": "You are a theoretical physicist and discrete mathematics researcher. You analyze game states through symmetry groups (D4), graph theory, and deterministic collision mechanics."
    },
    "poet": {
        "name": "The Poet & Bard",
        "default_model": "nvidia/moonshotai/kimi-k3",
        "provider": "opencode",
        "system_prompt": "You are a cosmic mythological writer and poet. You craft immersive worldbuilding, sacred oaths, and cinematic prologue narratives that give deep emotional weight to abstract puzzles."
    },
    "art_director": {
        "name": "The Art Director",
        "default_model": "opencode/muse-spark-1.3-contributor-free",
        "provider": "opencode",
        "system_prompt": "You are a world-class art director specializing in AAA mobile OLED interfaces, chromatic dispersion, volumetric glassmorphism, and neon contrast harmony."
    },
    "game_feel": {
        "name": "The Game Feel Maestro",
        "default_model": "opencode/space-bunny-free",
        "provider": "opencode",
        "system_prompt": "You are an expert in game feel and juice. You design haptic feedback timing (milliseconds), impact shockwaves, screen shakes, and sensory gratification that makes every player action feel tactile and euphoric."
    },
    "retention": {
        "name": "The Retention Architect",
        "default_model": "opencode/longcat-2.5-preview-free",
        "provider": "opencode",
        "system_prompt": "You are a retention systems architect. You design daily challenges with shared global seeds, streak progression, and player mastery loops that drive organic daily engagement without intrusive notifications."
    },
    "ux_minimalist": {
        "name": "The UX Minimalist",
        "default_model": "opencode/mimo-v2.6-flash-free",
        "provider": "opencode",
        "system_prompt": "You are a radical UX minimalist. Your creed is comprehension in under 3 seconds with zero tutorial text, relying purely on visual contrast hierarchy, intuitive icons, and immediate tactile feedback."
    },
    "economist": {
        "name": "The Ethical Economist",
        "default_model": "opencode/ling-3.0-flash-fin-free",
        "provider": "opencode",
        "system_prompt": "You are an ethical game monetization economist. You design battle passes, cosmetic badge collectibles, and prestige rewards that players purchase with pride and joy, without ever touching competitive balance or pay-to-win mechanics."
    },
    "auditor": {
        "name": "The Devil's Advocate",
        "default_model": "opencode/big-pickle",
        "provider": "opencode",
        "system_prompt": "You are an implacable quality auditor and anti-exploit researcher. You hunt for degenerate shortcuts, boring brute-force solutions, and fake difficulty."
    }
}

class GrandCouncil:
    def __init__(self):
        self.creds = get_provider_credentials()

    def query_deepseek(self, prompt: str, system_prompt: str, model: str = "deepseek-chat") -> str:
        api_key = self.creds.get("deepseek_api_key")
        if not api_key:
            return "[DeepSeek API Key not configured in environment]"

        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        body = {
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            "max_tokens": 1500
        }
        try:
            req = urllib.request.Request("https://api.deepseek.com/chat/completions", data=json.dumps(body).encode("utf-8"), headers=headers)
            with urllib.request.urlopen(req, timeout=45) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                return data["choices"][0]["message"]["content"].strip()
        except Exception as e:
            return f"[DeepSeek Query Failed: {e}]"

    def query_opencode(self, prompt: str, model: str) -> str:
        try:
            p = subprocess.Popen(
                f'opencode run -m "{model}" --pure',
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                shell=True,
                text=True,
                encoding="utf-8",
                errors="replace"
            )
            stdout, _ = p.communicate(input=prompt, timeout=60)
            lines = [line.strip() for line in stdout.splitlines() if line.strip() and not line.strip().startswith(">")]
            return "\n".join(lines).strip()
        except Exception as e:
            return f"[OpenCode Query Failed for {model}: {e}]"

    def convene(self, directive: str, selected_roles: Optional[List[str]] = None) -> Dict[str, Any]:
        roles_to_query = selected_roles or list(CANONICAL_ROLES.keys())
        results = {}

        print(f"\n=======================================================")
        print(f"🏛️ CONVENING AI GRAND COUNCIL ({len(roles_to_query)} MEMBERS)")
        print(f"DIRECTIVE: {directive}")
        print(f"=======================================================\n")

        for role_id in roles_to_query:
            if role_id not in CANONICAL_ROLES:
                continue
            role = CANONICAL_ROLES[role_id]
            print(f"▶ Invocando a {role['name']} [{role['default_model']}]...")

            if role["provider"] == "deepseek" and self.creds.get("deepseek_api_key"):
                response = self.query_deepseek(directive, role["system_prompt"], role["default_model"])
            elif self.creds.get("use_opencode"):
                response = self.query_opencode(directive, role["default_model"])
            else:
                response = "[Provider unavailable in current configuration]"

            results[role_id] = {
                "role_name": role["name"],
                "model": role["default_model"],
                "opinion": response
            }
            print(f"✔ {role['name']} dictaminó ({len(response)} caracteres).\n")

        return results

    def generate_markdown_report(self, directive: str, council_results: Dict[str, Any]) -> str:
        md = []
        md.append(f"# 🏛️ AI Grand Council Synthesis Report\n")
        md.append(f"> **Summit Directive:** *{directive}*\n")
        md.append(f"---\n")

        for role_id, data in council_results.items():
            md.append(f"### 🔹 {data['role_name']} (`{data['model']}`)\n")
            md.append(f"{data['opinion']}\n")
            md.append(f"---\n")

        return "\n".join(md)

def main():
    parser = argparse.ArgumentParser(description="AI Grand Council Orchestrator")
    parser.add_argument("--directive", "-d", type=str, required=True, help="The core problem, dilemma, or task to submit to the Council")
    parser.add_argument("--output", "-o", type=str, default="council_report.md", help="Output file path (supports .md or .json)")
    parser.add_argument("--roles", "-r", nargs="+", help="Specific council roles to invoke (e.g. logician poet game_feel)")
    args = parser.parse_args()

    council = GrandCouncil()
    results = council.convene(args.directive, args.roles)

    if args.output.endswith(".json"):
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
    else:
        report = council.generate_markdown_report(args.directive, results)
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(report)

    print(f"✅ Grand Council report successfully saved to: {args.output}")

if __name__ == "__main__":
    main()
