# GREEN WETLAND — DESIGN SYSTEM SPECIFICATION

> **Tagline:** Explore. Learn. Protect.  
> **Target Audience:** Junior High School Students (SMP / 12–15 years old) in Indonesia  
> **Theme:** Wetland Ecosystems & Environmental Conservation (Focus on Indonesian Wetlands & South Kalimantan)  
> **Anti-Slop Mode:** Active During Implementation

---

## 1. Core Visual Identity & Color Palette

The color system is derived strictly from natural wetland landscapes: peatlands (*lahan gambut*), mangrove forests, freshwater marshes (*rawa lebak/monoton*), and river basins (*sungai Barito & Martapura*).

| Role | Color Name | Hex Code | Purpose & Application |
|---|---|---|---|
| **Primary** | Forest Sage | `#5D866C` | Main brand color, primary CTA buttons, active navigation states, headers, progress bars. |
| **Secondary** | Earth Sand | `#C2A68C` | Secondary badges, supporting accents, interactive hover highlights, category indicators. |
| **Surface** | Warm Beige | `#E6D8C3` | Learning card surfaces, stat panels, knowledge check callout boxes, modal headers. |
| **Background** | Natural White | `#F5F5F0` | Main canvas background, high-readability text surfaces, clean breathing room. |
| **Deep Forest (Text)** | Wetland Charcoal | `#1E2D24` | Primary high-contrast typography, high-priority headings, accessible body text. |
| **Muted Sage** | River Mist | `#8EA898` | Secondary typography, metadata, timestamps, subtle borders. |
| **Accent Leaf** | Fresh Sprout | `#3E6B48` | Success states, correct answer highlights, achievement rewards. |
| **Peat Amber** | Peat Clay | `#B26E3A` | Warning states, conservation urgency callouts, energy/XP counters. |
| **Alert Rust** | Mangrove Red | `#A63A2E` | Incorrect answers, critical threat tags, danger indicators. |

---

## 2. Typography Hierarchy

- **Headings & Brand Title:** `Plus Jakarta Sans`, sans-serif (Weights: 600, 700, 800)
- **Body & Educational Prose:** `Inter`, sans-serif (Weights: 400, 500, 600)
- **Code & Scientific Classifications:** `SFMono-Regular`, Menlo, Consolas, monospace (italicized for binomial nomenclature: e.g., *Nasalis larvatus*)

### Type Scale
- `Display Hero`: 2.75rem – 3.25rem (44–52px), weight 800, line-height 1.15
- `H1 / Module Header`: 2.0rem – 2.25rem (32–36px), weight 700, line-height 1.25
- `H2 / Section Title`: 1.5rem – 1.75rem (24–28px), weight 700, line-height 1.3
- `H3 / Subsection Title`: 1.25rem – 1.35rem (20–22px), weight 600, line-height 1.4
- `Body Large (Intro)`: 1.125rem (18px), weight 400, line-height 1.6
- `Body Regular`: 1.0rem (16px), weight 400, line-height 1.65
- `Caption / Meta`: 0.875rem (14px), weight 500, line-height 1.5

---

## 3. Anti-Slop Architectural Rules

To prevent generic AI templates, this application adheres to:

1. **No Gratuitous SaaS Gradients:** Backgrounds remain organic and solid or subtle textured tones (`#F5F5F0`, `#E6D8C3`).
2. **Contextual Authentic Data:** Content focuses specifically on genuine Indonesian wetland biology:
   - *Bekantan* (*Nasalis larvatus*) — Mangrove & Rawa riparian endemic to Borneo
   - *Pesut Mahakam* (*Orcaella brevirostris*) — Freshwater riverine cetacean
   - *Purun Danau* (*Lepironia articulata*) — Peatland sedge used for sustainable weaving
   - *Pohon Galam* (*Melaleuca cajuputi*) — Dominant swamp tree tolerant of high acidity
   - *Ikan Haruan / Gabus* (*Channa striata*) — Resilient swamp predator with labyrinth organ
3. **Purpose-Driven Micro-Interactions:**
   - Feedback on quiz clicks is immediate, semantic, and educational.
   - Simulation sliders produce clear scientific ecological ripple effects.
   - Food chains visualize realistic trophic transfers (Producer $\to$ Primary $\to$ Secondary $\to$ Apex $\to$ Decomposer).
4. **Meaningful Hierarchy:**
   - No walls of identical cards. Layouts alternate between editorial spreads, anatomy diagram splits, interactive testing decks, and progress feeds.
5. **Accessibility & Contrast:**
   - All text complies with WCAG AA standard ($\ge 4.5:1$ contrast ratio). Buttons feature clear focus rings and tactile active states.

---

## 4. Component Patterns

- **Learning Drawer & Lesson Navigator:** Structured step-by-step progress with clear completion markers.
- **Interactive Anatomy & Food Web Canvas:** Clean SVG vectors with hoverable trophic nodes and directional energy transfer paths.
- **Eco Challenge Mini-Games:** Tactile cards with drop zones, clear confirmation buttons, and educational post-game debriefs.
- **Assessment Engine:** Timed or untimed multi-question decks with immediate rationale explanations upon submission.
- **Gamification Hub:** Level badge progression (`Wetland Beginner` to `Eco Champion`) with transparent XP breakdown.
