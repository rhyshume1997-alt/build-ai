# Slideshow spec

Default size: 1080 × 1350 (4:5). Alternative: 1080 × 1080 for a square X carousel.

Write slides as a list:

```json
[
  {
    "n": 1,
    "role": "hook",
    "headline": "",
    "body": "",
    "notes": "optional image direction; no fake photos of real jobs"
  }
]
```

Rules:

- One idea per slide
- Headline under about 8 words
- Body under about 25 words
- 5–8 slides unless the user sets another cap
- Last slide has one action
- Every claim traces to the source material
