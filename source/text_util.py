
# Student Project: Web Scraping for Georgetown University, Data Science & Analytics, Graduate School of Arts & Sciences (Course: Computational Linguistics/ Advanced Pyhton, DSAN 5400))
# Contact: rh1350@georgetown.edu
# Purpose: Data collection for academic purposes only, in accordance with the site's terms of service.

# This code is supported by @model{ChatGpt5.1}
# This code is supported by informatioin and code snippets from Data Science and Analytics (DSAN) 5000
# This code is supported by informatioin and code snippets from Data Science and Analytics (DSAN) 5400
# From DSAN 5400 notes: include docstring to explain purpose of code

from typing import List, Union
import re
import json

"""The functions defined here are used in run_clean_file.py script.
The functions defined here are for stop word removal and cleaning for
the Arabic code
"""

# def _try_import_stop_words_pkg():
#     try:
#         from stop_words import get_stop_words  # type: ignore
#         return get_stop_words
#     except Exception:
#         return None

# def _try_nltk_stopwords():
#     try:
#         import nltk
#         from nltk.corpus import stopwords
#         # ensure stopwords are downloaded
#         try:
#             stopwords.words("english")
#         except LookupError:
#             nltk.download("stopwords", quiet=True)
#         return lambda lang: stopwords.words(lang if lang != "arabic" else "arabic")
#     except Exception:
#         return None



# Minimal built-in fallbacks for a couple of languages (extend as needed)
_MINIMAL_FALLBACK = {
    # "english": [
    #     "the", "and", "is", "in", "it", "of", "to", "a", "for", "on", "that", "with"
    # ],
    "arabic": [
        "في", "من", "على", "و", "إلى", "عن", "أن", "كان", "ما", "لا"
    ]
}

_get_stop_words_impl = None

def get_stop_words_from_lang(lang: str) -> List[str]:
    """
    Return a list of stop words for Arabic language.
    lang: string like 'english' or 'arabic'
    """
    if _get_stop_words_impl:
        try:
            return list(_get_stop_words_impl(lang))
        except Exception:
            # fallback to minimal
            return list(_MINIMAL_FALLBACK.get(lang.lower(), []))
    else:
        return list(_MINIMAL_FALLBACK.get(lang.lower(), []))


# Simple cleaner
# Keep Arabic letters (U+0600–U+06FF) and ASCII letters/numbers/space; remove other punctuation
_PUNC_RE = re.compile(r"[^\w\s\u0600-\u06FF]")



def clean_text(text: str,
               lang: str = "arabic",
               remove_stopwords: bool = True,
               min_token_len: int = 2,
               return_tokens: bool = False) -> Union[str, List[str]]:
    """
    Basic cleaning + stopword removal.

    Parameters:
      - text: input string
      - lang: 'arabic' or 'english' (used to select stopwords; Arabic path preserves case)
      - remove_stopwords: whether to filter stopwords
      - min_token_len: minimum token length to keep
      - return_tokens: if True return list of tokens; else return joined cleaned string

    Returns: cleaned string or list of tokens
    """
    if text is None:
        return [] if return_tokens else ""

    s = str(text).strip()
    if not s:
        return [] if return_tokens else ""

    lang_l = (lang or "arabic").lower()
    stopwords = set(get_stop_words_from_lang(lang_l))

    # simple normalization:
    if lang_l.startswith("arab"):
        # for Arabic keep letters as-is; remove punctuation except Arabic letters/digits
        s = _PUNC_RE.sub(" ", s)
        s = re.sub(r"\s+", " ", s).strip()
    else:
        # lower-case and remove punctuation for non-Arabic (e.g., English)
        s = s.lower()
        s = _PUNC_RE.sub(" ", s)
        s = re.sub(r"\s+", " ", s).strip()

    tokens = [t for t in s.split() if len(t) >= min_token_len]

    if remove_stopwords and stopwords:
        tokens = [t for t in tokens if t not in stopwords]

    return tokens if return_tokens else " ".join(tokens)

def clean_file(in_path: str,
               json_path: str,
               out_path: str,
               lang: str = "arabic",
               remove_stopwords: bool = True,
               min_token_len: int = 2,
               return_tokens: bool = False):
    """
    Load a JSON file that is an array of objects, extract field at json_path,
    clean text using clean_text(), write cleaned JSONL to out_path, and return list of cleaned records.
    """
    
    cleaned = []
    parts = json_path.split(".")

    # Load the entire JSON array
    with open(in_path, "r", encoding="utf8") as f:
        data = json.load(f)  # Load the array-based JSON
        
        for rec in data:
            # drill into nested fields
            obj = rec
            for p in parts:
                if isinstance(obj, dict) and p in obj:
                    obj = obj[p]
                else:
                    obj = None
                    break

            if not isinstance(obj, str):
                continue

            cleaned_text = clean_text(
                obj,
                lang=lang,
                remove_stopwords=remove_stopwords,
                min_token_len=min_token_len,
                return_tokens=return_tokens
            )

            cleaned.append({"cleaned": cleaned_text})

    # Only write output if out_path is provided
    if out_path:
        with open(out_path, "w", encoding="utf8") as out:
            for c in cleaned:
                out.write(json.dumps(c, ensure_ascii=False) + "\n")
    
    return cleaned




# quick test run
# if __name__ == "__main__":
#     samples = [
#         "السوق يرتفع بعد بيانات اقتصادية إيجابية",
#         "Tech stocks tumble after earnings miss!"
#     ]
#     for s in samples:
#         print("ORIG:", s)
#         print("CLEAN (arabic):", clean_text(s, lang="arabic"))
#         print("CLEAN (english):", clean_text(s, lang="english"))
#         print("TOKENS (english):", clean_text(s, lang="english", return_tokens=True))
#         print("---")