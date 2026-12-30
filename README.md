# 🛡️ AI Security Prompt Guard (v4.0)

A simple baseline filter that flags common prompt-injection patterns (English and Arabic) using regex rules, assigns a risk score, and logs flagged prompts. It is a learning project, not a production defense: regex rules are easy to bypass.

### 🚀 Key Features:
* **Risk Scoring System:** Evaluates input prompts on a scale of 0-100 based on threat severity.
* **Pattern Detection:** Uses advanced Regex to catch obfuscated injection attempts (Arabic & English).
* **Security Logging:** Automatically logs flagged attempts with timestamps to `security_logs.txt`.

### 🛠️ Tech Stack:
* Python 3.x
* Regular Expressions (Re)
* Logging Systems

### 🛡️ Security Focused:
This tool is part of a broader practice in **Adversarial ML** and **AI Red Teaming**, focusing on defending models against prompt extraction and identity manipulation.

## Usage
    python main.py

Enter a prompt when asked. The tool prints a risk score (0-100) and an action (ALLOWED, FLAGGED, or BLOCKED), and appends flagged prompts to security_logs.txt.

## Limitations
- Detection relies on a few regex rules, so rephrased or obfuscated attacks can bypass it.
- Some benign prompts that contain trigger words may be flagged (false positives).
- It checks only the prompt text and does not model the target LLM's behavior.
- This is a learning project, not a production defense.
