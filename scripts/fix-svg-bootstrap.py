from pathlib import Path
import re

path = Path("minason.online.svg")
svg = path.read_text(encoding="utf-8")

bootstrap = """(function(){const XHTML_NS="http://www.w3.org/1999/xhtml";const root=document.querySelector("foreignObject").firstElementChild;const originalCreateElement=document.createElement.bind(document);const originalCreateElementNS=document.createElementNS.bind(document);const originalGetElementById=document.getElementById.bind(document);Object.defineProperty(document,"head",{get(){return root.querySelector("head")},configurable:true});Object.defineProperty(document,"body",{get(){return root.querySelector("body")},configurable:true});Object.defineProperty(document,"documentElement",{get(){return root},configurable:true});document.createElement=function(tagName,options){if(typeof tagName==="string"){return originalCreateElementNS(XHTML_NS,tagName,options)}return originalCreateElement(tagName,options)};document.createElementNS=function(namespaceURI,qualifiedName,options){if(namespaceURI==null||namespaceURI===XHTML_NS){return originalCreateElementNS(XHTML_NS,qualifiedName,options)}return originalCreateElementNS(namespaceURI,qualifiedName,options)};document.getElementById=function(id){try{const local=root.querySelector("#"+CSS.escape(id));if(local)return local}catch(e){}return originalGetElementById(id)};})();"""

replacement = '<script type="text/javascript"><![CDATA[' + bootstrap + ']]></script>'
pattern = re.compile(
    r'<script type="text/javascript"><!\[CDATA\[.*?\]\]></script>',
    re.DOTALL,
)
svg, count = pattern.subn(lambda _: replacement, svg, count=1)
if count != 1:
    raise SystemExit(f"Expected to replace exactly one bootstrap script; matched {count}")

path.write_text(svg, encoding="utf-8")
print("Repaired the first SVG XHTML bootstrap script.")
