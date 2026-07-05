# MathAgent: Structured Mathematics Assistant

MathAgent is a localized, high-precision agentic assistant designed to explain mathematical concepts, solve exam-style problems, and construct rigorous proofs. The system employs structured markdown-based **agent skills** for behavior and **grounding documents** (knowledge files) to prevent hallucinations.

---

## 🏛️ System Architecture

The project is divided into two distinct components:

```mermaid
graph TD
    A[User Request] --> B[System Prompt: SYSTEM.md]
    B --> C[Specialized Skills: .agents/skills/]
    C -->|Grounding Queries| D[Knowledge Base: knowledge/]
    C -->|Output Rendering| E[Markdown Response with LaTeX]
```

1. **Behavior & Instructions Layer (`.agents/`)**:
   * [SYSTEM.md](file:///.agents/SYSTEM.md): Defines global rules for LaTeX math notation, concept structures, and explanation constraints.
   * [skills/](file:///.agents/skills/): Contains specialized capabilities (e.g., `calculus`, `algebra`, `proof-assistant`, `geometry`). Each skill is defined by an individual `SKILL.md` containing name, description, Goal, Knowledge references, Instructions, Output Format, and Constraints.
2. **Knowledge Base Layer (`knowledge/`)**:
   * A structured library of mathematics categorized into logical folders (`algebra`, `calculus`, `geometry`, `number_theory`, `probability`, `trigonometry`, `combinatorics`, `linear_algebra`).
   * Documents include YAML frontmatter, strict math definitions, theorems, solved examples, and cross-references.

---

## 📁 Directory Structure

```text
Math tutor/
├── .agents/
│   ├── SYSTEM.md                  # Global agent rules
│   ├── scripts/                   # System automation and validation tools
│   │   ├── validate_skills.py
│   │   └── validate_knowledge.py
│   └── skills/                    # Domain specialized behaviors
│       ├── algebra/
│       ├── calculus/
│       ├── combinatorics-probability/
│       ├── exam-solver/
│       ├── formula-finder/
│       ├── functions/
│       ├── geometry/
│       ├── math-explainer/
│       ├── math-roadmap/
│       ├── number-theory/
│       ├── proof-assistant/
│       └── trigonometry/
├── knowledge/                     # Math grounding corpus (Markdown & LaTeX)
│   ├── algebra/
│   ├── calculus/
│   ├── combinatorics/
│   ├── geometry/
│   ├── linear_algebra/
│   ├── number_theory/
│   ├── probability/
│   └── trigonometry/
└── README.md                      # Onboarding documentation
```

---

## 🧪 Validation & Linting

To maintain system integrity, two verification scripts are provided under `.agents/scripts/`:

### 1. Skill Verification
Runs structural checks on all `.agents/skills/*/SKILL.md` files to ensure they contain valid YAML headers and all five mandatory sections:
```bash
python .agents/scripts/validate_skills.py
```

### 2. Knowledge Verification
Verifies case conventions, catches directory name spaces, checks YAML headers, and ensures that cross-referenced markdown links in the `related` metadata block exist:
```bash
python .agents/scripts/validate_knowledge.py
```
