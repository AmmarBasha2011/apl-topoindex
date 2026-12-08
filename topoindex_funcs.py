"""مولّد تلقائياً — مكتبة topoindex لـ APL.

مكتبة topoindex للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية topoindex، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOPOINDEX_FUNCS = {
    "توبوينديكس_وتيلس_جراف_وتيلس_مول_إلى_نكس": "topoindex.utils.graph_utils.mol_to_nx",
    "توبوينديكس_وتيلس_سميليس_إلى_نكس_سميليس_إلى_نكس": "topoindex.utils.smiles_to_nx.smiles_to_nx",
    "توبوينديكس_ينديسيس_بالابان_بالابان_فهرس": "topoindex.indices.balaban.balaban_index",
    "توبوينديكس_ينديسيس_رانديك_رانديك_فهرس": "topoindex.indices.randic.randic_index",
    "توبوينديكس_ينديسيس_زاجريب_أول_زاجريب_فهرس": "topoindex.indices.zagreb.first_zagreb_index",
    "توبوينديكس_ينديسيس_زاجريب_ثانية_زاجريب_فهرس": "topoindex.indices.zagreb.second_zagreb_index",
    "توبوينديكس_ينديسيس_هيبير_وينير_هيبير_وينير_فهرس": "topoindex.indices.hyper_wiener.hyper_wiener_index",
    "توبوينديكس_ينديسيس_وينير_وينير_فهرس": "topoindex.indices.wiener.wiener_index",
    "توبوينديكس_ينديسيس_يكسينتريك_كونيكتيفيتي_يكسينتريك_كونيكتيفيتي_فهرس": "topoindex.indices.eccentric_connectivity.eccentric_connectivity_index",
}

TOPOINDEX_CONSTS = {
}

IMPORT_MODULES = ['topoindex', 'topoindex.indices.balaban', 'topoindex.indices.eccentric_connectivity', 'topoindex.indices.hyper_wiener', 'topoindex.indices.randic', 'topoindex.indices.wiener', 'topoindex.indices.zagreb', 'topoindex.utils.graph_utils', 'topoindex.utils.smiles_to_nx']
IMPORT_CHECK = r"(?<![\w.])(?:topoindex)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOPOINDEX_HELP = [
    "# topoindex - مكتبة topoindex للغة APL",
]

_TOPOINDEX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _topoindex_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOPOINDEX_CONSTS:
        return TOPOINDEX_CONSTS[word]
    if word in TOPOINDEX_FUNCS:
        return TOPOINDEX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOPOINDEX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOPOINDEX_TOKEN.sub(_topoindex_replace, text)
