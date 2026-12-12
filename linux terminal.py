import os
import shutil
import datetime
import platform
import glob
def man():
    with open("ml", "r") as f:
        sections = f.read().split("---")

    for section in sections:
        lines = section.strip().splitlines()

        if lines and lines[0].strip() == command:
            print("\n".join(lines[1:]))
            return
        pass
history_list = []

while True:
        i = input("user@ling:~$: ")
        history_list.append(i)
        if i.startswith("echo"):
            print(i[5:])
        if i.startswith("cat"):
            with open(i[4:],'r') as gt:
                y=gt.read()
                print(y)
        if i.startswith("pwd"):
            print(os.getcwd())
        if i.startswith("ls"):
            for i, name in enumerate(os.listdir()):
                print(f'{i}.{name}')
        if i.startswith("man"):
            command = i[4:].strip()
            man()
        if i.startswith("mkdir"):
            os.makedirs(i[6:])
        if i.startswith("touch"):
            with open(i[6:],'a'):
                pass
        if i.startswith("rm"):
            os.remove(i[3:])
        if i.startswith("head"):
            with open(i[5:],'r') as jk:
                for line in jk.readlines()[:5]:
                    print(line, end="")
        if i.startswith("tail"):
            with open(i[5:],'r') as lk:
                for line in lk.readlines()[-5:]:
                    print(line, end="")
        if i.startswith("wc"):
            with open(i[3:],'r') as gt:
                k=gt.read()
            print(f"Lines: {len(k.splitlines())}")
            print(f"word: {len(k.split())}")
            print(f"characters: {len(k)}")
        if i.startswith("cd"):
               hg = i[3:].strip()

               if hg == "":
                  hg = os.path.expanduser("~")

                  try:
                      os.chdir(hg)
                  except OSError as b:
                      print(b)

        if i.startswith("clear"):
            os.system("cls" if os.name == "nt" else "clear")

        if i.startswith("rmdir"):
            hg = i[6:].strip()

            try:
                os.rmdir(hg)
            except OSError as b:
                print(b)

        if i.startswith("cp"):
            m = i[3:].strip().split()

            if len(m) >= 2:
                try:
                    if os.path.isdir(m[0]):
                        shutil.copytree(m[0], m[1])
                    else:
                        shutil.copy2(m[0], m[1])
                except OSError as b:
                    print(b)

        if i.startswith("mv"):
            m = i[3:].strip().split()

            if len(m) >= 2:
                try:
                    shutil.move(m[0], m[1])
                except OSError as b:
                    print(b)

        if i.startswith("help"):
               print("echo cat pwd ls man mkdir touch rm head tail wc")
               print("cd clear rmdir cp mv help exit date whoami uname")
               print("find grep history env tree")
           

        if i.startswith("exit"):
            break

        if i.startswith("date"):
           print(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
           
        if i.startswith("whoami"):
            print(os.getenv("USERNAME") or os.getenv("USER") or "unknown")

        if i.startswith("uname"):
            print(platform.platform())

        if i.startswith("find"):
            m = i[5:].strip().split()
            hg = m[0] if m else "."
            gf = m[1] if len(m) > 1 else "*"

            for j in glob.glob(os.path.join(hg, "**", gf), recursive=True):
                print(j)

        if i.startswith("grep"):
            m = i[5:].strip().split(maxsplit=1)

            if len(m) >= 2:
                gf = m[1]
                hg = m[0]

                try:
                    with open(gf, "r") as n:
                        for j, line in enumerate(n, start=1):
                            if hg in line:
                                print(f"{j}:{line}", end="")
                except OSError as b:
                    print(b)

        if i.startswith("history"):
            for j, n in enumerate(history_list, start=1):
                print(f"{j}  {n}")

        if i.startswith("env"):
            for j in sorted(os.environ):
                print(f"{j}={os.environ[j]}")

        if i.startswith("tree"):
            hg = i[5:].strip() or "."

            for gf, folders, n in os.walk(hg):
                j = gf.replace(hg, "").count(os.sep)
                m = "    " * j

                print(f"{m}{os.path.basename(gf)}/")

                for b in n:
                    print(f"{m}    {b}")