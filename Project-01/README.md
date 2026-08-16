# Rule-Based AI Chatbot 🤖

A simple, beginner-friendly chatbot built in Python using **rule-based logic** (`if`/`elif`/`else` and dictionary lookups). No machine learning or external libraries — just plain control flow and string handling to demonstrate the foundational concepts behind conversational AI.

## 📄 About

This project is contained in a single Jupyter notebook, [`AI_rule_base_Chat_bolt.ipynb`](./AI_rule_base_Chat_bolt.ipynb), and walks through four progressively refined versions of the same idea: a chatbot that matches user input against a predefined set of rules/responses. The versions are independent experiments rather than a single evolving app, so their exact behavior (recognized phrases, exit commands, fallback wording) differs slightly from cell to cell — see the breakdown below.

| Cell | Approach | Description |
|------|----------|-------------|
| 1 | `if`/`elif`/`else` matching | Uses keyword lists (`EXIT_COMMANDS`, `GREETING_WORDS`) and substring checks (e.g. `"how are you" in text`) for flexible matching. Guards against empty input with a "Please type something!" message. |
| 2 | Dictionary lookup (basic) | Uses a `responses` dictionary and `dict.get()` for exact-match replies. Minimal version with just `hello`, `hi`, and `bye`. |
| 3 | Dictionary lookup (expanded) | Adds more phrases (`how are you`, `what is your name`, `who are you`, `help`, `thanks`, `thank you`, etc.) and a friendlier fallback message. |
| 4 | Dictionary lookup (refactored) | Same idea as version 3, restructured with a dedicated `response()` function and clearer step-by-step comments. |

Each version normalizes input with `.lower().strip()` and loops with `while True` until an exit condition is met (see below — this differs by version).

## ✨ Features

- Recognizes greetings — exact set of words varies by version (e.g. `hi`, `hello`, `hey`, and in Cell 1 also `hiya`, `yo`)
- Cells 1, 3, and 4 respond to common questions such as `how are you` and `what is your name` (`who are you` is only recognized in Cells 3 and 4)
- Cells 1, 3, and 4 provide help on request (`help`, and in Cell 1 also `what can you do`)
- Cells 1, 3, and 4 respond to thanks (`thanks`, `thank you`)
- Falls back to a polite "I didn't understand" message for unrecognized input (exact wording differs per version)
- Only Cell 1 explicitly guards against empty input

### ⚠️ Exit commands differ by version

The README previously stated that every version exits on `bye`, `exit`, `quit`, or `goodbye`. That's only true for Cell 1. Actual behavior:

| Cell | Exits on | Notes |
|------|----------|-------|
| 1 | `bye`, `exit`, `quit`, `goodbye` | Full `EXIT_COMMANDS` list, matches an exact normalized string. |
| 2 | `exit` only | Saying `bye` prints "Goodbye! have a good day" but does **not** end the loop — you have to type `exit` afterward (or interrupt the kernel). |
| 3 | `exit` or `bye` | Both are checked explicitly in the loop. |
| 4 | `bye` only | There is no `exit` check at all — typing `exit` just returns the "I do not understand" fallback and the loop keeps running. |

If you want consistent exit behavior across all four cells, consider updating Cells 2 and 4 to check the same `EXIT_COMMANDS` list Cell 1 uses.

## 🛠️ Requirements

- Python 3.x
- Jupyter Notebook / JupyterLab (or any compatible environment such as VS Code or Google Colab)

No external packages are required — the project only uses Python's standard library.

## 🚀 How to Run

1. Clone this repository:
   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>
   ```
2. Launch Jupyter Notebook:
   ```bash
   jupyter notebook AI_rule_base_Chat_bolt.ipynb
   ```
3. Run the cells in order. Each cell is a self-contained chatbot version — running one starts an interactive `input()` loop in the notebook.
4. Type a message and press Enter to chat. Check the exit-commands table above for the word that ends that particular version (some only respond to `bye`, others only to `exit`).

> **Note:** Because the chatbot uses Python's `input()`, it runs interactively — it will prompt you for text directly in the notebook (or terminal, if you convert it to a `.py` script).

## 💬 Example Interaction (Cell 3)

```
Chatbot: Hello! Type 'exit' or 'bye' to end the chat.

You: hi
Chatbot: Hello!
You: how are you
Chatbot: I am doing great, thanks for asking!
You: what is your name
Chatbot: I am a simple rule-based chatbot.
You: thanks
Chatbot: You are welcome!
You: bye
Chatbot: Goodbye!
```

## 📚 What This Project Demonstrates

- Control flow with `if`/`elif`/`else`
- Dictionary-based lookups as a lightweight alternative to conditionals
- Basic string normalization (`.lower()`, `.strip()`) for robust input matching
- Iterative development — refining the same idea across multiple versions, including some rough edges (inconsistent exit commands, no empty-input handling) that are worth cleaning up as a next step
- The building blocks that more advanced AI chatbots (NLP/ML-based) later build upon

## 🔭 Possible Next Steps

- Merge the four versions into a single, configurable chatbot
- Standardize exit-command handling across all versions (reuse Cell 1's `EXIT_COMMANDS` list everywhere)
- Add empty-input guarding to Cells 2–4
- Add fuzzy/partial matching instead of exact dictionary keys
- Move to NLP-based intent matching (e.g. with spaCy or a simple classifier)
- Convert to a script (`.py`) with a proper CLI or web interface

## 📝 License

This project is open source and available for learning purposes. Feel free to fork and build on it.
