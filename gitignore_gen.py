#!/usr/bin/env python3
"""gitignore_gen - Generate .gitignore files. Zero deps."""
import sys
TEMPLATES={'python':['__pycache__/','*.py[cod]','*.egg-info/','dist/','build/','.venv/','*.egg','.pytest_cache/'],'node':['node_modules/','dist/','*.log','.env','coverage/'],'go':['*.exe','*.test','vendor/'],'rust':['target/','Cargo.lock'],'c':['*.o','*.out','*.exe','build/'],'java':['*.class','target/','.gradle/','build/']}
def main():
    if len(sys.argv)<2:print('Templates:',', '.join(sorted(TEMPLATES)));sys.exit(0)
    lines=['# Generated .gitignore','']
    for t in sys.argv[1:]:
        if t in TEMPLATES:lines.append(f'# {t}');lines.extend(TEMPLATES[t]);lines.append('')
    print('\n'.join(lines))
if __name__=='__main__':main()
