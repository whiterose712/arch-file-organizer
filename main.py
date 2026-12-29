from pathlib import Path

run_files = {}
python_files = {}
pic_files = {}
dir = {}
archives = {}

downloads_path = Path('/home/wrose/Downloads/')
list = downloads_path.iterdir()
for item in list:
    if item.is_file():
        if item.suffix == '.sh' or item.suffix == '' or item.suffix == '.bat' or item.suffix == '.exe':
            run_files[item.name] = item.name
        if item.suffix == '.py':
            python_files[item.name] = item.name
        if item.suffix == '.zip' or item.suffix == '.rar' or item.suffix == '.7z' or item.suffix == '.tar.gz':
            archives[item.name] = item.name

c = 0
if len(run_files):
    print("Executable files:")
    for i in run_files:
        c+=1
        print(f"   {c} -", run_files[i])
    c = 0
if len(python_files) > 0:
    print("Python files:")
    for i in python_files:
        c += 1
        print(f"   {c} -", python_files[i])
    c = 0
if len(archives) > 0:
    print("Archives:")
    for i in archives:
        c += 1
        print(f"   {c} -", archives[i])
    c = 0