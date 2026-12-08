"""Four-layer guardrail pipeline.

Runs sanitization, structural isolation, schema validation, and output
scanning in order, in deterministic code outside the model. Sample inputs;
standard library only.

Run: python guardrail_pipeline.py
"""

import json, re
def layer1(text):
    return re.sub(r"<[^>]+>", "", text)[:15000]
def layer2(text):
    return "<untrusted_candidate_resume>" + text + "</untrusted_candidate_resume>"
def layer3(raw):
    obj = json.loads(raw)
    assert isinstance(obj["score"], int) and 0 <= obj["score"] <= 100
    assert len(obj["summary"]) <= 500
    return obj
def layer4(obj):
    assert "555-" not in obj["summary"], "PII in output"
    return obj
clean = layer1("<b>Python developer</b> with SQL skills")
print("layer1+2:", layer2(clean))
good = layer3('{"score": 84, "summary": "Strong Python and SQL match.", "citations": ["Python developer"]}')
print("layer3+4 passed:", layer4(good))
