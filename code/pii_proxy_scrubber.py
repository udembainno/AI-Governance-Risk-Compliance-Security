"""PII and proxy scrubber.

Removes direct identifiers and bias proxies from resume text before it
reaches the model. Sample text; standard library only.

Run: python pii_proxy_scrubber.py
"""

import re
text = "Jane Doe, jane@example.com, 555-010-2233, ZIP 50309, Class of 2016, Python developer"
text = re.sub(r"[\w.]+@[\w.]+", "[EMAIL]", text)
text = re.sub(r"\d{3}-\d{3}-\d{4}", "[PHONE]", text)
text = re.sub(r"\b\d{5}\b", "[ZIP]", text)
text = re.sub(r"Class of \d{4}", "[GRAD YEAR]", text)
text = text.replace("Jane Doe", "[NAME]")
print(text)
