
### **LLM Research Notes: GPT vs Claude vs Gemini**  
**Date:** May 2026

#### 1. Context Windows

| Model                  | Context Window          | Notes |
|------------------------|-------------------------|-------|
| GPT-4.1 / GPT-5 Series | 1 Million tokens        | Strong & consistent performance |
| Claude 4.6 (Sonnet/Opus) | 1 Million tokens      | Excellent long-context coherence |
| Gemini 2.5 Pro         | 1M – 2 Million tokens   | Largest context window |

**Comparison Summary:**
- **Long Document Handling**: Gemini is best
- **Long Conversations & Coherence**: Claude performs better
- **Practical Limit**: Effective recall often drops after 200K–500K tokens

---

#### 2. Pricing (Per Million Tokens)

| Model                   | Input Price      | Output Price     | Best For |
|-------------------------|------------------|------------------|----------|
| Gemini 2.5 Flash/Pro    | $0.30 – $2.00    | $1 – $12         | High volume, long context |
| GPT-4.1 / GPT-5         | $1.75 – $2.50    | $8 – $15         | Balanced usage |
| Claude Sonnet 4.6       | $3.00            | $15.00           | Quality work |
| Claude Opus 4.6         | $5.00            | $25.00           | Premium / Complex tasks |

**Key Insight:**  
Tokens directly affect product cost. Gemini is most economical for high-volume applications.

---

#### 3. Strength Areas

| Area                        | Best Model     | Reason |
|-----------------------------|----------------|--------|
| Coding                      | Claude         | Best code quality and large codebase understanding |
| Reasoning                   | Claude         | Superior logical & multi-step reasoning |
| Long Context                | Gemini         | Largest window with good performance |
| Speed & Cost Efficiency     | Gemini Flash   | Fastest and cheapest |
| Multimodal (Image/Video)    | Gemini         | Native strength |
| Creative Writing            | GPT            | Most natural and creative output |
| Enterprise Safety & Compliance | Claude      | Strongest safety features |

---

#### 4. Production Tradeoffs – When to Choose Which?

- **Choose Claude** when:  
  Complex coding, deep reasoning, agents, codebases, or high safety needed.

- **Choose Gemini** when:  
  Long documents, high volume usage, low cost, multimodal (images/video), or large context required.

- **Choose GPT** when:  
  Best overall ecosystem, reliable tool calling, general-purpose applications, or mature developer tools needed.

