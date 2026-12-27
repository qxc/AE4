import csv
import subprocess
import os

def createBoss(name, setup, rules, hp, image, expDifficulty, nightDifficulty, exhaustEffect):
    code = "\\begin{tikzpicture} \n\draw[black] \shapeCard; \\newline"
    code += "\\newcommand{\Or}{\\textbf{OR}};"
    code += "\n\draw[ultra thick] (\cardwidth/2, \cardheight*.45) rectangle (0, \cardheight); \n"
    code += "\\name{" + name + " \image{" + image + "} \hp{" + hp + "}};\n"
    code += "\setup{" + setup + "}\n"
    code += "\\rules{" + rules + "};"
    code += "\\expDifficulty{" + expDifficulty + "};"
    code += "\\nightDifficulty{" + nightDifficulty + "};"
    code += "\\exhaustEffect{" + exhaustEffect + "};"
    code += "\n\end{tikzpicture}\n\n"
    return code

def defaultProcess(text):
    newText1 = text.replace("@6", "\Money ")
    newText2 = newText1.replace(" newline", " \\newline")
    newText3 = newText2.replace("@__", "\\newline ")
    return newText3

def processBoss(fileName="sheet.csv"):
    baseFile = "ZXbSheet"
    texFile = baseFile + ".tex"
    pdfFile = baseFile + ".pdf"

    if not os.path.exists(fileName):
        return

    with open(texFile, "w", encoding="utf-8") as f:
        f.write(makeHeader())

        with open(fileName, newline="", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)
            if not reader.fieldnames:
                f.write("\n \\end{center} \n \\end{document}")
                return

            # Normalize CSV column names once (e.g., "Health " -> "health")
            reader.fieldnames = [
                field.strip().lower() if field is not None else ""
                for field in reader.fieldnames
            ]

            def get_col(row, column_name, default=""):
                key = column_name.strip().lower()
                value = row.get(key)
                return default if value is None else value.strip()

            for row in reader:
                if get_col(row, "Card Status") == "":
                    continue

                name = get_col(row, "Name")
                unleash = get_col(row, "Unleash")  # kept in case you use it later

                setup1 = get_col(row, "Setup")
                setup = defaultProcess(setup1)

                rules1 = get_col(row, "Rules")
                rules = defaultProcess(rules1)

                hp = get_col(row, "Health")
                image = get_col(row, "Image")
                expDifficulty = get_col(row, "Expert Difficulty")
                nightDifficulty = get_col(row, "Nightmare Difficulty")
                exhaustEffect = get_col(row, "Exhaust Effect")

                char = createBoss(
                    name, setup, rules, hp, image,
                    expDifficulty, nightDifficulty, exhaustEffect
                )
                f.write(char)

        f.write("\n \\end{center} \n \\end{document}")

    print(makeHeader())
    compileFile(texFile)
    subprocess.Popen([pdfFile], shell=True)

def makePDF(name, char):
    fileName = "bossSheet" + name + ".tex"
    f = open(fileName, "w")
    f.write(makeHeader())
    f.write(char)
    f.write("\n \end{center} \n \end{document}")
    f.close()
    compileFile(fileName)
    
def compileFile(fileName):
    proc=subprocess.Popen(['pdflatex',fileName])
    proc.communicate()

def makeHeader():
    header ="\\nonstopmode\n\\documentclass{article}\n\input{libs.tex}\n\input{colors.tex}\n\\usepackage[none]{hyphenat}"
    header += "\n\input{tikzcardsTwo.tex}"
    header += "\n\input{tikzBoss.tex}"
    header += "\n\\begin{document}\n\\begin{center}\n\pagestyle{empty}"
    return header



processBoss()
