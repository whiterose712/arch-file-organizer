from pathlib import Path

run_files = {}
code_files = {}
pic_files = {}
dir = {}
archives = {}

downloads_path = Path('/home/wrose/Downloads/')
list = downloads_path.iterdir()
for item in list:
    if item.is_file():
        if item.suffix in ('.sh', '', '.bat', '.exe'):
            run_files[item.name] = item.name
        if item.suffix  in ('.py', '.cpp', '.c', '.rs', '.asm', '.hpp', '.h', '.java', '.js'):
            code_files[item.name] = item.name
        if item.suffix in ('.rar', '.zip', '.7z', '.') or item.suffixes == '.tar.gz':
            archives[item.name] = item.name
        if item.suffix in ('.png', '.jpg', '.mp3'):
            pic_files[item.name] = item.name
    elif item.is_dir():
        dir[item.name] = item.name
c = 0
if len(run_files):
    print("Executable files:")
    for i in run_files:
        c+=1
        print(f"   {c} -", run_files[i])
    c = 0
if len(code_files) > 0:
    print("Python files:")
    for i in code_files:
        c += 1
        print(f"   {c} -", code_files[i])
    c = 0
if len(archives) > 0:
    print("Archives:")
    for i in archives:
        c += 1
        print(f"   {c} -", archives[i])
    c = 0
if len(pic_files):
    print("Pictures:")
    for i in pic_files:
        c += 1
        print(f"   {c} -", pic_files[i])
    c = 0
if len(dir) > 0:
    print("Dirs:")
    for i in dir:
        c += 1
        print(f"   {c} -", dir[i])
    c = 0
