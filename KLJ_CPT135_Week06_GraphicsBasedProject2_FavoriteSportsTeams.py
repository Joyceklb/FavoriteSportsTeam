"""
----------------------------------------------------------------------------------------------------------
    Name:		KLJ_CPT135_Week06_GraphicsBasedProject2_FavoriteSportsTeams
    Author:		Karen Joyce
    Language:	Python
    Date:		2025-09-22
    Purpose:	The purpose of this program is to create a graphical user 
                interface that displays a user's favorite sports teams.
----------------------------------------------------------------------------------------------------------
    Change Log
----------------------------------------------------------------------------------------------------------
    Who		Date		Reason
    KLJ		2025-09-22	Original Version of Code
----------------------------------------------------------------------------------------------------------
"""
from graphics import *
import os
print("Current working directory is:", os.getcwd())


def main():
    # Create a window
    win = GraphWin("Favorite Sports Teams", 600, 450)
    win.setBackground("lightblue")

    # Title
    title = Text(Point(300, 35), "My Favorite Sports Teams")
    title.setSize(14)
    title.setStyle("bold")
    title.draw(win)

    # White panel to contain the logo
    panel = Rectangle(Point(150, 70), Point(450, 330))
    panel.setFill("white")
    panel.setOutline("gray40")
    panel.setWidth(2)
    panel.draw(win)

    # Three pseudo-buttons (rectangles + labels)
    # Blues
    btn1 = Rectangle(Point(40, 340), Point(180, 392))
    btn1.setFill("gainsboro"); btn1.setOutline("dimgray"); btn1.setWidth(2)
    btn1.draw(win)
    Text(Point(110, 366), "Blues").draw(win)

    # Cardinals
    btn2 = Rectangle(Point(210, 340), Point(350, 392))
    btn2.setFill("gainsboro"); btn2.setOutline("dimgray"); btn2.setWidth(2)
    btn2.draw(win)
    Text(Point(280, 366), "Cardinals").draw(win)

    # Savannah Bananas
    btn3 = Rectangle(Point(380, 340), Point(520, 392))
    btn3.setFill("gainsboro"); btn3.setOutline("dimgray"); btn3.setWidth(2)
    btn3.draw(win)
    Text(Point(450, 366), "Savannah Bananas").draw(win)

    # Load the three logo images (centered)
    # IMPORTANT: Place Blues.gif, Cardinals.gif, SavannahBananas.gif
    # in the SAME folder as this .py file.
    center = Point(300, 200)
    img_blues = Image(center, "media/Blues.gif")
    img_cards   = Image(center, "media/Cardinals.gif")
    img_bananas = Image(center, "media/SavannahBananas.gif")

    # track which logo is currently shown: 0 = none, 1 = Blues, 2 = Cardinals, 3 = Bananas
    current = 0

    # Main loop (Chapter 5: while + if/elif; click outside buttons -> sentinel to end)
    while True:
        pt = win.getMouse()
        x = pt.x
        y = pt.y

        # inside Blues button?
        if (40 <= x <= 180) and (340 <= y <= 392):
            if current == 2:
                img_cards.undraw()
            if current == 3:
                img_bananas.undraw()
            if current != 1:
                img_blues.draw(win)
            current = 1
            title.setText("St. Louis Blues \nclick another button, \nor click elsewhere to close.")

        # inside Cardinals button?
        elif (210 <= x <= 350) and (340 <= y <= 392):
            if current == 1:
                img_blues.undraw()
            if current == 3:
                img_bananas.undraw()
            if current != 2:
                img_cards.draw(win)
            current = 2
            title.setText("St. Louis Cardinals \nclick another button, \nor click elsewhere to close.")

        # inside Savannah Bananas button?
        elif (380 <= x <= 520) and (340 <= y <= 392):
            if current == 1:
                img_blues.undraw()
            if current == 2:
                img_cards.undraw()
            if current != 3:
                img_bananas.draw(win)
            current = 3
            title.setText("Savannah Bananas \nclick another button, \nor click elsewhere to close.")

        # click outside buttons -> end program (sentinel-style exit)
        else:
            break

    win.close()

if __name__ == "__main__":
    main()

# NOTE:
# Python couldn’t find my .gif files when using just the filenames.
# I fixed this by pointing to the full file paths:
#   C:\PythonProgramFiles\Week06\Blues.gif
#   C:\PythonProgramFiles\Week06\Cardinals.gif
#   C:\PythonProgramFiles\Week06\SavannahBananas.gif
# This works on my PC, but may not work on your computer. I will make sure to 
# include the .gif files in the Week06 zip file. 
