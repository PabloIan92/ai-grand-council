---
name: ai-grand-council
description: >-
  Orchestrates deliberative Grand Councils across multiple frontier AI models
  (DeepSeek, Kimi, Nemotron, Llama, OpenAI Codex, Gemini, Claude Opus/Sonnet,
  and specialized OpenCode agents) to solve complex software engineering,
  game design, refactoring, and architectural dilemmas without single-model bias.
license: MIT
metadata:
  author: Pablo Ian (PabloIan92) & Antigravity
  version: "1.0.0"
---

# 🏛️ AI Grand Council (Gran Consejo de IAs)

The **AI Grand Council** is an agentic framework and orchestration workflow that convenes a multi-model deliberative summit of specialized AI frontier models to debate, audit, and co-design solutions for mission-critical software, game architecture, and product decisions.

Instead of relying on the perspective, blind spots, or hallucinations of a single AI model, the Grand Council assigns specialized roles to different models according to their distinct cognitive strengths, runs parallel queries, and synthesizes a battle-tested consensus plan.

---

## 🎯 When to Use This Skill

Activate this skill when:
- **Facing a major architectural pivot:** Deciding whether to change core tech stacks, engines, or game loops.
- **Breaking out of degenerate or lazy designs:** When an existing implementation feels boring, repetitive, or academic.
- **Requiring multi-disciplinary expertise:** Combining mathematical rigor, visual art direction, lore, game feel, retention economics, and security auditing in a single turnaround.
- **Eliminating single-model bias:** Validating hypotheses with contrasting frontier models (e.g. DeepSeek vs. Nemotron vs. OpenAI vs. Claude vs. Gemini).

---

## 👥 The Canonical Council Roles

| Council Member | Specialized Model | Focus Area |
| :--- | :--- | :--- |
| **The Logician** | `deepseek-chat` / `deepseek-reasoner` | 100% deterministic algorithms, mathematical game loops, PSPACE complexity, zero-luck mechanics. |
| **The Physicist** | `nvidia/llama-3.1-nemotron-70b` | Symmetry groups ($D_4$), discrete graph modeling, collision determinism, formal state spaces. |
| **The Poet & Bard** | `moonshotai/kimi-k3` / `kimi-k2.6` | Lore, mythological worldbuilding, poetic narrative prologues, emotional connection. |
| **The Art Director** | `opencode/muse-spark-1.3` / `dall-e-3` / `imagen-3` | Color theory (OLED deep contrast, chromatic dispersion, volumetric glassmorphism, HDR particles). |
| **The Game Feel Maestro**| `opencode/space-bunny-free` | Sensory juice, micro-interactions, haptic feedback pulses (ms), screen shake, sound cues. |
| **The Retention Architect**| `opencode/longcat-2.5-preview` | Daily streak architecture, global shared seeds, leaderboards, organic non-intrusive retention. |
| **The UX Minimalist** | `opencode/mimo-v2.6-flash` | Friction-free onboarding, comprehension in under 3 seconds without text, contrast hierarchy. |
| **The Ethical Economist**| `opencode/ling-3.0-flash` | Fair F2P cosmetics, battle passes, player pride, zero pay-to-win mechanics. |
| **The Devil's Advocate** | `opencode/big-pickle` | Anti-exploit audit, finding degenerate shortcuts, eliminating fake complexity. |
| **The Lead Architect** | `claude-3-5-sonnet` / `claude-3-opus` / `gemini-3.7-pro` | System integrity, concurrency, garbage-collection profiling, clean architecture (MVI/MVVM). |

---

## ⚡ Quickstart Execution

### 1. Configure Credentials Securely
Create a `.env` file from `.env.example`:
```bash
cp .env.example .env
```
Populate your environment variables. **No API keys should ever be hardcoded into scripts or committed to git.**

### 2. Run the Grand Council
```bash
python scripts/council_orchestrator.py --topic "Redesign our mobile puzzle to be 100% deterministic" --output council_synthesis.json
```

Or run via Python API:
```python
from scripts.council_orchestrator import GrandCouncil

council = GrandCouncil()
synthesis = council.convene_summit(
    directive="Design a deterministic space puzzle game with a 4-act comic prologue",
    models=["deepseek", "nemotron", "kimi", "muse_spark", "space_bunny", "mimo"]
)
print(synthesis.summary)
```

---

## 📋 The 4-Step Grand Council Protocol

```mermaid
graph TD
    A["1. Define Directive & Constraints"] --> B["2. Assign Specialized AI Personas"]
    B --> C["3. Parallel Multi-Model Invocations"]
    C --> D["4. Adversarial Cross-Audit & Consensus Synthesis"]
    D --> E["Actionable Architecture & Code Deployment"]
```

1. **Directive Definition:** Frame the problem with hard constraints (e.g. *"Must be 100% deterministic, 0% guessing, complete board visible from turn 1"*).
2. **Role Assignment:** Match questions to model capabilities. Never ask all models the same generic question; ask each model what it is uniquely world-class at answering.
3. **Execution:** Query via official REST APIs or the OpenCode CLI in parallel or batched streams.
4. **Consensus Synthesis:** Compile perspectives into a single unified design document, highlighting consensus points, creative disagreements, and the ultimate implementation path.
