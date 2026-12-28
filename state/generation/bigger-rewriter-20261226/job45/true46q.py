import json, re
Q = """NOTES were the basis of TEXT. Go through TEXT and list every factual statement (figure, name, date, study, quotation, claim about how something is) that is neither in the NOTES nor common knowledge an attentive reader would accept, and every one that says a note differently than it is. Opinions, advice, plain reasons and examples don't count. Reply with JSON only: {"new": ["short quote"], "changed": ["short quote -> what the note says"]}

NOTES
%s

TEXT
%s"""
js = lambda s: json.loads(re.search(r'\{.*\}', s, re.S).group(0), strict=False)
