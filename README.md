# 🏛️ AI Grand Council (Gran Consejo de Inteligencias Artificiales)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Multi-AI Consensus](https://img.shields.io/badge/Architecture-Multi--Model%20Consensus-blueviolet.svg)](#)
[![Security: Zero Secret Exposure](https://img.shields.io/badge/Security-Zero%20Secret%20Exposure-brightgreen.svg)](#)

> **"Un solo modelo de IA tiene sesgos y zonas ciegas. Un consejo de modelos especializados alcanza la excelencia."**

**AI Grand Council** es un framework de orquestación y skill agéntico de código abierto diseñado para convocar cumbres deliberativas entre múltiples modelos de inteligencia artificial de frontera (**DeepSeek**, **Kimi**, **Nemotron**, **Llama**, **OpenAI Codex**, **Gemini**, **Claude Opus/Sonnet** y agentes especializados). 

En lugar de pedirle a un único modelo que resuelva un problema complejo —lo que frecuentemente conduce a respuestas genéricas, atajos perezosos o alucinaciones—, el **Gran Consejo** asigna roles cognitivos especializados a cada modelo, ejecuta consultas simultáneas y sintetiza un plan de acción riguroso y consensuado.

---

## 🌟 ¿Por qué el Gran Consejo supera a una sola IA?

```mermaid
graph TD
    User["Dilema Crítico / Idea de Proyecto"] --> Council["🏛️ AI Grand Council Orchestrator"]
    Council --> M1["⚡ DeepSeek (Lógica Matemática & PSPACE)"]
    Council --> M2["🔬 Nemotron (Física & Álgebra de Simetría D4)"]
    Council --> M3["🌙 Kimi (Lore, Poesía & Narrativa Sagrada)"]
    Council --> M4["🎨 Muse Spark (Estética OLED AAA & Partículas)"]
    Council --> M5["🐰 Space Bunny (Game Feel & Háptica Sensorial)"]
    Council --> M6["📱 Mimo (UX Minimalista & Regla de los 3s)"]
    Council --> M7["💎 Ling (Economía Ética & Pase Estelar)"]
    Council --> M8["🥒 Big Pickle (Auditor Anti-Exploits)"]
    Council --> M9["🧠 Claude Opus/Sonnet (Arquitectura de Sistemas)"]
    M1 & M2 & M3 & M4 & M5 & M6 & M7 & M8 & M9 --> Synthesis["✨ Síntesis Consensuada & Código Inmune a Sesgos"]
```

1. **Especialización Cognitiva:** Kimi destaca en poesía y narrativa cósmica; Nemotron en teoría de grupos de simetría y matemáticas discretas; DeepSeek en lógica determinista sin azar; Space Bunny en vibraciones hápticas y satisfacción física; Claude Opus en limpieza de arquitectura y memory leaks.
2. **Debate Dialéctico y Adversarial:** El modelo auditor (*Big Pickle*) desafía activamente las propuestas de los demás buscando atajos aburridos o fallos de diseño.
3. **Erradicación del Azar y la Pereza:** Si una propuesta depende de suerte o mecánicas baratas, el consejo la desmantela inmediatamente.

---

## 👥 Miembros Canónicos del Consejo

| Rol | Modelo Recomendado | Especialidad en el Consejo |
| :--- | :--- | :--- |
| **El Lógico** | `deepseek-chat` / `deepseek-reasoner` | Algoritmos 100% deterministas, teoría de grafos, cero azar ciego. |
| **El Físico** | `nvidia/llama-3.1-nemotron-70b` | Grupos diedrales ($D_4$), física discreta de rebotes y simetrías. |
| **El Bardo & Poeta** | `moonshotai/kimi-k3` / `kimi-k2.6` | Lore mitológico, juramentos, prólogos en cómic y resonancia emocional. |
| **El Director de Arte**| `opencode/muse-spark-1.3` | Paletas OLED (`#050711`), refracción cromática y partículas HDR. |
| **El Maestro del Feel**| `opencode/space-bunny-free` | 'Juice', pulsos hápticos (45 ms), ondas expansivas y gratificación táctil. |
| **El Arquitecto de Retención**| `opencode/longcat-2.5-preview` | Rachas diarias, semillas globales compartidas y desafíos de 3 minutos. |
| **El Minimalista UX** | `opencode/mimo-v2.6-flash` | Comprensión en 3 segundos sin texto tutorial aburrido, jerarquía visual. |
| **La Economista Ética**| `opencode/ling-3.0-flash` | Pases estelares y cosméticos puros (estelas de partículas, badges reales). |
| **El Abogado del Diablo**| `opencode/big-pickle` | Caza de exploits, eliminación de laberintos accidentales y anti-fuerza bruta. |
| **El Arquitecto Jefe** | `claude-3-5-sonnet` / `claude-3-opus` | Concurrencia, StateFlows inmutables, prevención de fugas y código limpio. |

---

## 🔒 Seguridad: Cero Exposición de Secretos

El repositorio ha sido diseñado bajo estándares estrictos de ciberseguridad:
- **Cero claves embebidas:** Ninguna API key o token sensible se almacena en el código.
- **Variables de Entorno:** Todas las credenciales se leen a través de `os.environ` o un archivo local `.env` explícitamente ignorado por `.gitignore`.
- **Plantilla `.env.example` segura:** Solo contiene valores marcadores (`your_key_here`).

---

## 🚀 Instalación y Uso Rápido

### 1. Clonar el Repositorio
```bash
git clone https://github.com/PabloIan92/ai-grand-council.git
cd ai-grand-council
```

### 2. Configurar Credenciales
Copia la plantilla y coloca tus claves de API según los proveedores que utilices:
```bash
cp .env.example .env
```
*(Puedes usar solo las APIs que tengas disponibles; el orquestador se adapta dinámicamente).*

### 3. Convocar al Gran Consejo vía CLI
```bash
python scripts/council_orchestrator.py \
  --directive "Rediseñar un juego móvil frustrante hacia un puzzle 100% determinista con cómic introductorio" \
  --output reporte_cumbre.md
```

### 4. Uso como Módulo Python
```python
from scripts.council_orchestrator import GrandCouncil

council = GrandCouncil()
verdictos = council.convene(
    directive="¿Cómo estructurar un sistema de combate PvP sin latencia destructiva?",
    selected_roles=["logician", "physicist", "auditor"]
)

print(council.generate_markdown_report("PvP Architecture", verdictos))
```

---

## 🧩 Integración como Skill en Agentes de IA

Este repositorio incluye la especificación formal [`SKILL.md`](./SKILL.md) compatible con:
- **Google Antigravity Agent CLI** (`~/.agents/skills/ai-grand-council`)
- **OpenCode CLI**
- **Cursor & Claude Code**
- **Sistemas Multi-Agente MCP**

Para activarlo en cualquier agente, simplemente copia la carpeta a tu directorio de skills o clónalo dentro de `.agents/skills/`:
```bash
git clone https://github.com/PabloIan92/ai-grand-council.git ~/.agents/skills/ai-grand-council
```

---

## 💎 Producción en Vivo: Suite de Agentes Especialistas en Poe

Como caso de uso insignia de monetización y arquitectura multi-agente, el AI Grand Council diseñó y desplegó la **[Poe AI Specialist Agents Suite](https://github.com/PabloIan92/poe-specialist-agents-suite)**:
* 12 Agentes autónomos activos 24/7 en Quora/Poe para revisión de código, auditoría de Smart Contracts Web3, valuación financiera DCF, contratos legales y copywriting de conversión.
* Repositorio oficial y directorio de bots en vivo: [`PabloIan92/poe-specialist-agents-suite`](https://github.com/PabloIan92/poe-specialist-agents-suite).

---

## 📜 Licencia

Publicado bajo la licencia de código abierto **MIT**. Creado por [Pablo Ian (PabloIan92)](https://github.com/PabloIan92) junto a **Antigravity**. Libre para uso personal, comercial y educativo.
