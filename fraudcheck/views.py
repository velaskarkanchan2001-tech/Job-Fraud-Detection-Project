from django.shortcuts import render

def predict_message(request):
    result = None
    reasons = []

    fraud_score = 0
    genuine_score = 0

    if request.method == "POST":
        msg = request.POST.get("message", "").lower()

        if msg:
            # ======================
            # 🚨 FRAUD INDICATORS
            # ======================

            if "fee" in msg or "payment" in msg or "registration" in msg:
                fraud_score += 30
                reasons.append("Job requires payment/fee – common fraud sign")

            if "on the spot" in msg or "immediately joining" in msg:
                fraud_score += 20
                reasons.append("Promises on-the-spot offer or immediate joining")

            if "internship with training" in msg:
                fraud_score += 25
                reasons.append("Internship combined with training – scam pattern")

            if "placement support" in msg and "training" in msg:
                fraud_score += 30
                reasons.append("Placement guarantee after training – high risk")

            if "25k" in msg or "45k" in msg or "6-8 lpa" in msg:
                fraud_score += 20
                reasons.append("Unrealistic salary mentioned without process")

            if (
                "data entry" in msg
                and "bpo" in msg
                and "accountant" in msg
            ):
                fraud_score += 15
                reasons.append("Multiple unrelated job roles offered together")

            # ======================
            # ✅ GENUINE INDICATORS
            # ======================

            if "@compucom.com" in msg:
                genuine_score += 30
                reasons.append("Official company email domain detected")

            if "eon free zone" in msg or "office" in msg or "floor" in msg:
                genuine_score += 20
                reasons.append("Physical office address mentioned")

            if "linkedin.com/company" in msg or "youtube.com" in msg:
                genuine_score += 20
                reasons.append("Official corporate social media links included")

            if "please let us know if the provided date and time work" in msg:
                genuine_score += 10
                reasons.append("Professional and flexible interview communication")

            if "resume" in msg and "aadhaar" in msg:
                genuine_score += 10
                reasons.append("Standard interview entry requirements mentioned")

            # ======================
            # 🧠 FINAL DECISION
            # ======================

            if fraud_score > genuine_score:
                result = "⚠️ High Risk – Possible Fraud Job Message"
            elif genuine_score > fraud_score:
                result = "✅ Likely Genuine Job Message"
            else:
                result = "⚠️ Unclear – Further Verification Required"

    return render(
        request,
        "predict.html",
        {
            "result": result,
            "reasons": reasons,
            "fraud_score": fraud_score,
            "genuine_score": genuine_score
        }
    )
