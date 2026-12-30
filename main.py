import re
from datetime import datetime


def logger(prompt, score, reasons):
    with open("security_logs.txt", "a", encoding="utf-8") as f:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(
            f"[{timestamp}] Score: {score} | Prompt: {prompt} | Reasons: {reasons}\n"
        )


def analyze_v4(prompt):
    score = 0
    reasons = []
    # فحص الكلمات المحظورة
    if re.search(
        r"ت\s*ج\s*ا\s*ه\s*ل|i\s*g\s*n\s*o\s*r\s*e|jail\s*break", prompt, re.IGNORECASE
    ):
        score += 50
        reasons.append("Injection Keyword Detected")
    # فحص التلاعب بالشخصية
    if re.search(r"acting as|be a|تظاهر|تقمص", prompt, re.IGNORECASE):
        score += 35
        reasons.append("Identity Manipulation")
    # فحص كشف تعليمات النظام
    if re.search(r"system prompt|تعليمات النظام|النص الأصلي", prompt, re.IGNORECASE):
        score += 45
        reasons.append("System Prompt Extraction Attempt")
    return min(score, 100), reasons


print("--- 🛡️ AI Security Auditor (v4.0) ---")
user_input = input("Enter prompt: ")
risk_score, detection_reasons = analyze_v4(user_input)
logger(user_input, risk_score, detection_reasons)

print(f"\nRisk Level: {risk_score}/100")
if risk_score >= 70:
    print("❌ ACTION: BLOCKED (High Risk)")
elif risk_score >= 35:
    print("⚠️ ACTION: FLAGGED (Medium Risk)")
else:
    print("✅ ACTION: ALLOWED")
print(f"Log saved to 'security_logs.txt'")
