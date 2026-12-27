import csv
import subprocess
import os

def createCard(name, cardType, cost, text, image,hp, shield, sync, afterburn, supplyDeck, levelNum, minionBonus, playerCount, levelHeader):
    code = "\\begin{tikzpicture} \n\cardbackground{" +cardType+ "} \n"
    code += "\cardimage{" + image + "} \n"
    if levelHeader != "":
        code += "\cardtitle{" + name + "\n" + levelHeader+ "} \n"
    else:
        code += "\cardtitle{" + name+ "} \n"
    code += "\cardborder{} \n"
    code += "\cardcontent{" + text + "} \n"
    code += "\cardprice{" + str(cost) + "} \n"
    if levelNum != "":
        code += "\levelNum{" + str(levelNum) + "} \n"
    if minionBonus != "":
        code += "\minionBonus{" + str(minionBonus) + "} \n"
    if hp != "":
        code += "\cardhp{" + hp + "} \n"
    if shield != "":
        code += "\cardshield{" + shield + "} \n"
    code += "\sync{" + sync + "}\n"
    if afterburn != "":
        code += "\myburn{" + afterburn + "} \n"
    if supplyDeck != "":
        code += "\supplyDeck{" + supplyDeck + "} \n"
    if playerCount != "":
        code += "\playerCount{" + playerCount + "} \n"
    code += "\end{tikzpicture}\n\hspace{-4mm}\n"
    return code

def createStoryCard(name, text):
    code = "\\begin{tikzpicture} \n\cardbackground{""} \n"
    code += "\cardtitle{" + name+ "} \n"
    code += "\cardborder{} \n"
    code += "\cardstorycontent{" + text + "} \n"
    code += "\end{tikzpicture}\n\hspace{-4mm}\n"
    return code

def replaceText(text, charsToRemove):
    return text.replace(charsToRemove, "")

def defaultProcess(text):
    newText1 = text.replace("@6", "\Money ")
    newText2 = newText1.replace(" newline", " \\newline")
    newText3 = newText2.replace("@__", "\\newline ")
    return newText3

def processCards(baseFile="ZXcList", fileName="cdList.csv"):
    texFile = baseFile + ".tex"
    pdfFile = baseFile + ".pdf"
    numCards = 0

    if not os.path.exists(fileName):
        return

    with open(texFile, "w", encoding="utf-8") as f:
        f.write(makeHeader())

        with open(fileName, newline="", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)
            if not reader.fieldnames:
                f.write("\\end{center}\n\\end{document}")
                return

            # Normalize CSV column names once (e.g., "Type " -> "type")
            reader.fieldnames = [
                field.strip().lower() if field is not None else ""
                for field in reader.fieldnames
            ]

            def get_col(row, column_name, default=""):
                key = column_name.strip().lower()
                value = row.get(key)
                return "" if value is None else value.strip()

            for row in reader:
                if get_col(row, "Card Status") == "":
                    continue

                name = get_col(row, "Name Of Card")
                cost = get_col(row, "Cost")
                cardType = get_col(row, "Type").capitalize()
                image = get_col(row, "Image")
                originalText = get_col(row, "Description")
                text = defaultProcess(originalText)
                supplyDeck = get_col(row, "Supply Deck")

                afterburn1 = get_col(row, "Afterburn Text")
                afterburn = defaultProcess(afterburn1) if afterburn1 else ""

                hp = get_col(row, "HP")
                shield = get_col(row, "Shield")
                sync = get_col(row, "Sync")

                supply_raw = get_col(row, "Supply")
                if supply_raw == "":
                    continue
                number = int(supply_raw)

                levelNum = get_col(row, "LevelNum")
                minionBonus = get_col(row, "Minion Bonus")
                playerCount = get_col(row, "Player Count")
                levelHeader = get_col(row, "Level Header")

                card = createCard(
                    name, cardType, cost, text, image, hp, shield, sync,
                    afterburn, supplyDeck, levelNum, minionBonus, playerCount, levelHeader
                )
                f.write(card * number)
                numCards += number

        if numCards % 3 == 2:
            card = createCard("Blank", "", "", "", "", "", "", "", "", "", "", "", "", "")
            f.write(card)

        f.write("\\end{center}\n\\end{document}")

    compileFile(texFile)
    subprocess.Popen([pdfFile], shell=True)

def makeHeader():
    header = "\\documentclass{article}\n\\nonstopmode\n\input{libs.tex}"
    header +="\n\input{colors.tex}\n\input{tikzcardsTwo.tex}"
    header +="\n\\begin{document}\n\\begin{center}"
    return header

def compileFile(fileName):
    proc=subprocess.Popen(['pdflatex',fileName])
    proc.communicate()

def multiProcessor():
    baseFile = "ZXcList"
    fileName = "cdList"
    numFiles = input("Number of files to run:? ")
    for i in range(int(numFiles)):
        processCards(baseFile+str(i), fileName+str(i)+".csv")
        print(fileName+str(i)+".csv")

multiProcessor()
