# Day 3 — LLM Fundamentals

## LLM Basics

LLM (Large Language Model) = AI model trained on massive text data to understand and generate language.

Examples: GPT-4o, Claude 3.5, Gemini 1.5, Llama 3.1

Uses: chatbots, copilots, RAG, coding assistants, summarization, AI agents

---

## Core Working Principle

LLMs work via next-token prediction: `"The capital of France is"` → `"Paris"` ; generation happens sequentially token-by-token.

---

## Pretraining

Pretraining = large-scale training phase where model learns language patterns from:

* books
* websites
* code
* articles
* research papers

Flow:

```text
Massive data
↓
Tokenization
↓
Next-token prediction
↓
Weight updates
↓
Repeated billions/trillions of times
```

Pretraining teaches:

* language patterns
* reasoning patterns
* coding structure
* statistical relationships

---

## Parameters

Parameters = learned weights inside model.

| Small | Medium | Large |
| ----- | ------ | ----- |
| 7B    | 70B    | 405B  |

More parameters:

* better reasoning
* better generalization
* higher memory/cost/GPU usage

---

## RLHF

RLHF = Reinforcement Learning from Human Feedback

Purpose:
align model behavior with human preferences.

Flow:

```text
Pretrained model
↓
Humans rank responses
↓
Reward model learns preferences
↓
Model optimized using reinforcement learning
```

RLHF improves:

* helpfulness
* safety
* conversational quality
* instruction following

---

## Tokenization

LLMs process:

# tokens, not raw text.

Tokens may be:

* words
* subwords
* punctuation
* character chunks

Example:

```text
"unbelievable"
→ ["un", "believ", "able"]
```

---

## Why Tokens Matter

Tokens affect:

* pricing
* latency
* memory usage
* context limits
* inference cost

---

## Context Window

Context window = total tokens visible at once (prompt + history + instructions + output).

Examples: 8K, 128K, 200K, 1M

Larger context → better long conversations & document understanding, but higher memory, latency, and cost.

---

## Inference Parameters

Inference parameters control generation behavior.

| Parameter                | Purpose                                                         | Low Value Behavior                                        | High Value Behavior                                    |
| ------------------------ | --------------------------------------------------------------- | --------------------------------------------------------- | ------------------------------------------------------ |
| Temperature              | Controls creativity/randomness                                  | stable, deterministic, good for coding/math/factual tasks | creative, diverse, good for brainstorming/storytelling |
| Top-k                    | Limits generation to top K probable tokens                      | safer, focused outputs                                    | more diverse outputs                                   |
| Top-p (Nucleus Sampling) | Selects tokens until cumulative probability reaches threshold P | focused generation                                        | adaptive/diverse generation                            |
| Max Tokens               | Limits maximum output length                                    | shorter responses, lower cost/latency                     | longer responses, higher cost                          |

```python
max_tokens = 200
```

---

## Streaming

Streaming = tokens generated gradually in real time.
Used in:

* ChatGPT typing effect
* chatbots
* copilots
  Benefits:
* better UX
* lower perceived latency

---

## API Basics

API allows applications to interact with LLMs programmatically.

Typical workflow:

```text
Prompt
↓
API request
↓
LLM inference
↓
Generated response
```

---

## OpenAI Setup

```bash
pip install -r requirements.txt   # install dependencies
python main.py                    # run application
```

requirements.txt → `openai`, `python-dotenv`
.env → `OPENAI_API_KEY=your_api_key`

---

## Gemini Setup

requirements.txt → `google-generativeai`, `python-dotenv`
.env → `GEMINI_API_KEY=your_api_key`

---

## Gemini API Example

```python
import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-1.5-flash-latest")

response = model.generate_content(
    "Explain Docker simply"
)

print(response.text)
```

---

## Temperature Experiment

```python
generation_config={
    "temperature": 0
}
```

Low temperature → focused, stable outputs

```python
generation_config={
    "temperature": 1.0
}
```

High temperature → creative, diverse outputs

---

## Token Usage Tracking

```python
print(response.usage_metadata)
```

Shows:

* prompt_token_count
* candidates_token_count
* total_token_count

---

## Important Learnings

* LLMs fundamentally predict next tokens
* Pretraining teaches patterns
* RLHF aligns behavior
* Tokens directly affect pricing and latency
* Context windows act like temporary memory
* Inference parameters shape model behavior
* Streaming improves AI UX
* APIs are core to AI product development
* AI engineering heavily involves cost/performance optimization
