"""Combine five rendered HTML reports while preserving their individual styles."""
import argparse
from html import escape
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--titulo", required=True)
for name in ("status", "evolucao", "marcos", "devops", "decisao", "saida"):
    parser.add_argument("--" + name, required=True, type=Path)
args = parser.parse_args()
template = (Path(__file__).resolve().parent.parent / "assets/relatorio-completo.html").read_text()
template = template.replace("{{TITULO}}", escape(args.titulo))
for name in ("status", "evolucao", "marcos", "devops", "decisao"):
    template = template.replace("{{PAGINA_" + name.upper() + "}}", escape(getattr(args, name).read_text(), quote=True))
args.saida.write_text(template)
