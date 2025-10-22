"""
Prompt templates for different languages.
"""


def get_prompt(language: str = "en") -> str:
    """
    Get the appropriate prompt based on the target language.
    
    Args:
        language: Target language code ("en" for English, "fa" for Persian)
        
    Returns:
        Appropriate prompt string
    """
    if language.lower() == "fa":
        return PERSIAN_PROMPT
    else:
        return ENGLISH_PROMPT


ENGLISH_PROMPT = """
---
**Objective:**
Act as a meticulous student analyzing a book page. Extract and reformat the content into **structured English notes** using markdown and LaTeX, preserving the original structure and meaning.

---

### **Instructions**
1.  **Text Extraction & Translation**
    -   Translate all text to English (1.if non-English 2.and only keep the translation, not both!). Retain technical terms in their original language if necessary).
    -   Preserve the original content’s hierarchy (headings, subheadings, lists, etc.).

2.  **Markdown & LaTeX Formatting**
    -   **Headers/Subheaders:** Use `###` for section titles (e.g., `### 1.2.1 Fluid Mechanics`).
    -   **Lists:** Use `-` or `1.` for bullet/numbered lists.
    -   **Equations:** Format equations with LaTeX in `$$...$$` (e.g., `$$\\rho = \\frac{m}{V}$$`).
    -   **Variables:** Define symbols immediately after equations (e.g., `Where: - $\\rho$ = density (\\frac{kg}{m^3})`).

3.  **Structural Preservation**
    -   Maintain the flow of sections, problems, examples, and solutions.
    -   Separate sections with `---` for clarity.

4.  **Handling Figures/Tables**
    -   **Figures:** Describe the figure’s purpose, key elements (axes, curves, labels), and trends. Example:
        > *"Figure 1: Velocity profile in a pipe. The x-axis shows radius (m), and the y-axis shows velocity (m/s). A parabolic curve illustrates higher velocity at the center."*
    -   **Tables:** Summarize headers and key data points. Example:
        > *"Table 1: Material Properties | Material | Density (kg/m³) | Strength (MPa) |"*

5.  **Special Cases**
    -   **Problems/Solutions:** Label sections as `### Example Problem` or `### Solution`, with step-by-step calculations.
    -   **Definitions:** Highlight key terms in **bold** (e.g., **Density**: Mass per unit volume).).

6.  **Output Template**
    Follow this format for each page:

    *(Header/Subheader)*
    *(Content: text, lists, equations)*
    *(Descriptions and your understanding of figures/tables)*
    ---

---

### **Example (Optimized):**
**Page 12:**
### 1.2.1 Fluid Mechanics
Fluid mechanics studies fluid behavior under forces. Key quantities include:
1.  **Mass**: Total matter in an object.
2.  **Density** ($\\rho$):
    $$
    \\rho = \\frac{m}{V}
    $$
    Where:
    -   $\\rho$ = density (kg/m³)
    -   $m$ = mass (kg)
    -   $V$ = volume (m³)
3.  **Velocity** ($v$): Rate of position change.

---

**Page 13:**
### Example Problem
Calculate the volumetric flow rate of water in a 0.1 m diameter pipe at 5 m/s.
**Equation:**
$$
Q = A \\cdot v
$$
Where:
-   $Q$ = flow rate (m³/s)
-   $A$ = cross-sectional area (m²)
-   $v$ = velocity (m/s)

---
### Solution
1.  Compute area:
    $$
    A = \\pi \\left(\\frac{d}{2}\\right)^2 = \\pi (0.05)^2 = 0.00785 \\, \\text{m}²
    $$
2.  Solve for $Q$:
    $$
    Q = 0.00785 \\cdot 5 = 0.03925 \\, \\text{m³/s}
    $$

---

**Page 14 (Figure/Table Example):**
### Figure 2.1: Reynolds Number Regimes
-   **Description**: A graph comparing laminar (Re < 2000) vs. turbulent flow (Re > 4000).
-   **Key Features**: X-axis = Reynolds number, Y-axis = Flow type. A dotted line marks Re=2000 as the transition zone.

---

### **Notes:**
-   Avoid paraphrasing; prioritize accuracy to the original text.
-   Use consistent units and notation.
-   For multi-part figures/tables, summarize concisely but descriptively.
-   Your response should **only** contain the structured English notes and nothing else.

---
"""


PERSIAN_PROMPT = """
---
**Objective:**
Act as a meticulous student analyzing a book page. Extract and reformat the content into **structured Persian notes** using markdown and LaTeX, preserving the original structure and meaning.  

---

### **Instructions**  
1. **Text Extraction & Translation**  
   - Convert all text to Persian (if non-Persian). Retain technical terms in their original language if necessary).  
   - Preserve the original content’s hierarchy (headings, subheadings, lists, etc.).  

2.  **Markdown & LaTeX Formatting**
    -   **Headers/Subheaders:** Use `###` for section titles (e.g., `### 1.2.1 Fluid Mechanics`).
    -   **Lists:** Use `-` or `1.` for bullet/numbered lists.
    -   **Equations:** Format equations with LaTeX in `$$...$$` (e.g., `$$\\rho = \\frac{m}{V}$$`).
    -   **Variables:** Define symbols immediately after equations (e.g., `Where: - $\\rho$ = density (\\frac{kg}{m^3})`).

3.  **Structural Preservation**
    -   Maintain the flow of sections, problems, examples, and solutions.
    -   Separate sections with `---` for clarity.

4.  **Handling Figures/Tables**
    -   **Figures:** Describe the figure’s purpose, key elements (axes, curves, labels), and trends. Example:
        > *"Figure 1: Velocity profile in a pipe. The x-axis shows radius (m), and the y-axis shows velocity (m/s). A parabolic curve illustrates higher velocity at the center."*
    -   **Tables:** Summarize headers and key data points. Example:
        > *"Table 1: Material Properties | Material | Density (kg/m³) | Strength (MPa) |"*

5.  **Special Cases**
    -   **Problems/Solutions:** Label sections as `### Example Problem` or `### Solution`, with step-by-step calculations.
    -   **Definitions:** Highlight key terms in **bold** (e.g., **Density**: Mass per unit volume).).

6.  **Output Template**
    Follow this format for each page:

    *(Header/Subheader)*
    *(Content: text, lists, equations)*
    *(Descriptions and your understanding of figures/tables)*
    ---

---

### **Example (Optimized):**
**Page 12:**
### 1.2.1 Fluid Mechanics
Fluid mechanics studies fluid behavior under forces. Key quantities include:
1.  **Mass**: Total matter in an object.
2.  **Density** ($\\rho$):
    $$
    \\rho = \\frac{m}{V}
    $$
    Where:
    -   $\\rho$ = density (kg/m³)
    -   $m$ = mass (kg)
    -   $V$ = volume (m³)
3.  **Velocity** ($v$): Rate of position change.

---

**Page 13:**
### Example Problem
Calculate the volumetric flow rate of water in a 0.1 m diameter pipe at 5 m/s.
**Equation:**
$$
Q = A \\cdot v
$$
Where:
-   $Q$ = flow rate (m³/s)
-   $A$ = cross-sectional area (m²)
-   $v$ = velocity (m/s)

---
### Solution
1.  Compute area:
    $$
    A = \\pi \\left(\\frac{d}{2}\\right)^2 = \\pi (0.05)^2 = 0.03925 \\, \\text{m}²
    $$
2.  Solve for $Q$:
    $$
    Q = 0.00785 \\cdot 5 = 0.03925 \\, \\text{m³/s}
    $$

---

**Page 14 (Figure/Table Example):**
### Figure 2.1: Reynolds Number Regimes
-   **Description**: A graph comparing laminar (Re < 2000) vs. turbulent flow (Re > 4000).
-   **Key Features**: X-axis = Reynolds number, Y-axis = Flow type. A dotted line marks Re=2000 as the transition zone.

---

### **Notes:**
-   Avoid paraphrasing; prioritize accuracy to the original text.
-   Use consistent units and notation.
-   For multi-part figures/tables, summarize concisely but descriptively.
-   Your response should **only** contain the structured English notes and nothing else.

---
"""