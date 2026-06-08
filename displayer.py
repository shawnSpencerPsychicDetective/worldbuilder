from agent import Agent
from world import *
from pathlib import Path
import webbrowser
import tempfile

sys_prom="Your sole purpose is to take the lore given in JSON schema display it in a"
sys_prom+=" markdown format. DO NOT MODIFY THE LORE."
sys_prom+=" DO NOT FORGET DETAILS."
sys_prom+=" DO NOT CHANGE STUFF"
sys_prom+=" SIMPLY TAKE THE LORE. AND MAKE IT INTO A MARKDOWN DOCUMENT. AS IT IS!"
sys_prom+="\nBut ensure you arrange everything in a Chronological manner."
sys_prom+=" Without changing anything!"

dis=Agent(name="Displayer", system_prompt=sys_prom, temperature=0.1, top_p=0.1)

def generate_markdown(world_name):
    lore=load_world(world_name)
    prompt="Write the above lore in a markdown cell format in chronological order AS IT IS."
    print("Generating markdown")
    markdown=dis.run(prompt=prompt,context=lore)
    with open(f"markdowns/{world_name}.md","w") as f:
        f.write(markdown)

def read_markdown(path):
    try:
        return path.read_text(encoding='utf-8')
    except UnicodeDecodeError:
        # fallback for old Windows files (0x97, smart quotes, etc.)
        return path.read_text(encoding='cp1252')


def open_markdown_rendered(rel_path: str, new_window: bool = True):
    md_path = Path(rel_path).expanduser().resolve()
    if not md_path.is_file():
        raise FileNotFoundError(f"Markdown not found: {md_path}")

    try:
        import markdown
    except ImportError:
        raise ImportError("Run: pip install markdown")

    md_text = read_markdown(md_path)
    html_body = markdown.markdown(
        md_text,
        extensions=['extra', 'fenced_code', 'tables', 'toc']
    )

    # wrap in minimal HTML so browser renders nicely
    html = f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>{md_path.name}</title>
<style>
body {{ max-width: 800px; margin: 40px auto; padding: 0 20px;
       font-family: system-ui, sans-serif; line-height: 1.6; }}
pre {{ background: #f5f5f5; padding: 12px; overflow-x: auto; }}
code {{ font-family: ui-monospace, SFMono-Regular, Consolas, monospace; }}
</style>
</head>
<body>{html_body}</body>
</html>"""

    with tempfile.NamedTemporaryFile('w', delete=False, suffix='.html', encoding='utf-8') as f:
        f.write(html)
        tmp_path = Path(f.name)

    webbrowser.open(tmp_path.as_uri(), new=1 if new_window else 2)
