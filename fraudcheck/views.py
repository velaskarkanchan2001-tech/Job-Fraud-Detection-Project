from django.shortcuts import render

def predict_message(request):
    result = None
    reasons = []

    if request.method == "POST":
        msg = request.POST.get("message", "").lower()

        if msg:
            # 1️⃣ Money / fee fraud
            if "fee" in msg or "payment" in msg or "registration" in msg:
                reasons.append("Job requires payment, which is a common fraud sign")

            # 2️⃣ Instant offer
            if "on the spot" in msg or "immediately joining" in msg:
                reasons.append("Promises on-the-spot offer or immediate joining")

            # 3️⃣ Multiple job roles
            if (
                "data entry" in msg
                and "bpo" in msg
                and "accountant" in msg
            ):
                reasons.append("Multiple unrelated job roles offered in one message")

            # 4️⃣ Unrealistic salary
            if "25k" in msg or "45k" in msg:
                reasons.append("High salary mentioned without detailed interview process")

            # Final decision
            if reasons:
                result = "⚠️ Fraud Job Message"
            else:
                result = "✅ Looks like a Genuine Job Message"

    return render(
        request,
        "predict.html",
        {
            "result": result,
            "reasons": reasons
        }
    )
