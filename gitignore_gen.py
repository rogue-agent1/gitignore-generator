#!/usr/bin/env python3
"""gitignore_gen - Generate .gitignore from built-in templates."""
import sys

TEMPLATES = {
    'python': ['__pycache__/','*.py[cod]','*$py.class','*.so','dist/','build/','*.egg-info/','*.egg','.eggs/','.venv/','venv/','env/','.env','*.whl','.mypy_cache/','.pytest_cache/','.tox/','.coverage','htmlcov/'],
    'node': ['node_modules/','.npm','dist/','build/','*.tgz','.env','.env.local','coverage/','.next/','.nuxt/','*.log'],
    'go': ['bin/','*.exe','*.test','*.out','vendor/'],
    'rust': ['target/','Cargo.lock','*.pdb'],
    'java': ['*.class','*.jar','*.war','target/','.idea/','.gradle/','build/','out/'],
    'c': ['*.o','*.so','*.a','*.out','*.exe','build/','*.dSYM/'],
    'general': ['.DS_Store','Thumbs.db','*.swp','*.swo','*~','.idea/','.vscode/','*.log','tmp/','temp/'],
    'docker': ['.dockerignore','docker-compose.override.yml'],
    'terraform': ['.terraform/','*.tfstate','*.tfstate.*','crash.log','*.tfvars'],
}

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print(f"Usage: gitignore_gen.py TEMPLATE [...]\nTemplates: {', '.join(TEMPLATES)}"); return
    if args[0] == 'list':
        for k,v in TEMPLATES.items(): print(f"  {k}: {len(v)} patterns")
        return
    lines = set()
    for t in args:
        if t.startswith('-'): continue
        patterns = TEMPLATES.get(t, [])
        if not patterns: print(f"# Unknown: {t}", file=sys.stderr); continue
        lines.update(patterns)
    out = '\n'.join(sorted(lines))
    if '-o' in args:
        with open('.gitignore','w') as f: f.write(out + '\n')
        print("Written to .gitignore")
    else:
        print(out)

if __name__ == '__main__': main()
