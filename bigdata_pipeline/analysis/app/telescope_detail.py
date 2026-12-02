"""Detailed explanation of every chart and map, per theme: DETAIL_BY_THEME[theme][stem] = {"fr": md, "en": md, "ru": md}."""
import detail_theme1, detail_theme2, detail_theme3, detail_theme4, detail_theme5

DETAIL_BY_THEME = {"theme1": detail_theme1.DETAIL, "theme2": detail_theme2.DETAIL, "theme3": detail_theme3.DETAIL,
                   "theme4": detail_theme4.DETAIL, "theme5": detail_theme5.DETAIL}
DETAIL = {stem: d for t in DETAIL_BY_THEME.values() for stem, d in t.items()}


def detail_text(stem: str, lang: str) -> str:
    """Markdown explanation in `lang` (falls back to French if a language is missing)."""
    d = DETAIL.get(stem)
    if not d:
        return ""
    return d.get(lang) or d.get("fr", "")