"""Static UX/performance audit for index.html: payload, render-blocking, a11y basics."""
import os,re
html=open("index.html").read()
checks={
 "html_under_15kb": os.path.getsize("index.html")<15000,
 "viewport_meta": 'name="viewport"' in html,
 "lang_attr": 'lang="en"' in html,
 "focus_styles": "focus:" in html,
 "responsive_grid": "sm:grid-cols-2" in html and "lg:grid-cols-3" in html,
 "semantic_landmarks": all(t in html for t in ["<header","<main","<nav","<article"]),
 "no_inline_event_handlers": "onclick" not in html,
 "tailwind_utilities_used": len(re.findall(r'class="[^"]*(?:flex|grid|rounded|shadow)',html))>=5,
}
for k,v in checks.items(): print(("PASS" if v else "FAIL"),k)
assert all(checks.values())
