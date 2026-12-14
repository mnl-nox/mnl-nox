#!/usr/bin/env python3
"""Dependency-free validation for the MNL-NOX static portfolio."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import sys

ROOT = Path(__file__).resolve().parents[1]
HTML_FILE = ROOT / "index.html"

class SiteAudit(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.duplicates = []
        self.anchors = []
        self.local_files = []
        self.external_blank = []
        self.inline_handlers = []
        self.javascript_urls = []
        self.insecure_urls = []
        self.csp = ""
        self.referrer = ""

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        element_id = attrs.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicates.append(element_id)
            self.ids.add(element_id)

        for name, value in attrs.items():
            if name.lower().startswith("on"):
                self.inline_handlers.append(f"{tag}[{name}]")
            if name in ("href", "src") and value:
                value = value.strip()
                if value.lower().startswith("javascript:"):
                    self.javascript_urls.append(value)
                if value.lower().startswith("http://"):
                    self.insecure_urls.append(value)
                parsed = urlsplit(value)
                if value.startswith("#"):
                    self.anchors.append(value[1:])
                elif not parsed.scheme and not parsed.netloc and parsed.path:
                    self.local_files.append(parsed.path)

        if tag == "a" and attrs.get("target", "").lower() == "_blank":
            rel = set(attrs.get("rel", "").lower().split())
            if not {"noopener", "noreferrer"}.issubset(rel):
                self.external_blank.append(attrs.get("href", "(sem href)"))

        if tag == "meta" and attrs.get("http-equiv", "").lower() == "content-security-policy":
            self.csp = attrs.get("content", "")
        if tag == "meta" and attrs.get("name", "").lower() == "referrer":
            self.referrer = attrs.get("content", "")

def main():
    if not HTML_FILE.is_file():
        print("ERRO: index.html não encontrado")
        return 1

    audit = SiteAudit()
    audit.feed(HTML_FILE.read_text(encoding="utf-8"))
    errors = []

    if audit.duplicates:
        errors.append(f"IDs duplicados: {', '.join(audit.duplicates)}")
    missing_anchors = sorted(set(audit.anchors) - audit.ids)
    if missing_anchors:
        errors.append(f"Âncoras inexistentes: {', '.join(missing_anchors)}")
    if audit.external_blank:
        errors.append(f"Links target=_blank sem noopener+noreferrer: {', '.join(audit.external_blank)}")
    if audit.inline_handlers:
        errors.append(f"Event handlers inline não permitidos: {', '.join(audit.inline_handlers)}")
    if audit.javascript_urls:
        errors.append(f"URLs javascript: não permitidas: {', '.join(audit.javascript_urls)}")
    if audit.insecure_urls:
        errors.append(f"URLs HTTP não criptografadas: {', '.join(audit.insecure_urls)}")

    required_directives = ("default-src 'self'", "script-src 'self'", "style-src 'self'",
                           "object-src 'none'", "base-uri 'self'", "frame-src 'none'")
    for directive in required_directives:
        if directive not in audit.csp:
            errors.append(f"CSP sem diretiva obrigatória: {directive}")
    if "'unsafe-inline'" in audit.csp or "'unsafe-eval'" in audit.csp:
        errors.append("CSP contém unsafe-inline ou unsafe-eval")
    if audit.referrer != "strict-origin-when-cross-origin":
        errors.append("Referrer-Policy meta ausente ou permissiva")

    for relative in audit.local_files:
        path = (ROOT / relative).resolve()
        if ROOT.resolve() not in path.parents and path != ROOT.resolve():
            errors.append(f"Referência local tenta sair da raiz do site: {relative}")
        elif not path.is_file():
            errors.append(f"Arquivo local referenciado não encontrado: {relative}")

    if errors:
        print("FALHA NA VALIDAÇÃO DO SITE:")
        for error in errors:
            print(f" - {error}")
        return 1

    print(f"OK: {len(audit.ids)} IDs únicos; {len(audit.local_files)} arquivos locais; baseline de segurança validada.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
