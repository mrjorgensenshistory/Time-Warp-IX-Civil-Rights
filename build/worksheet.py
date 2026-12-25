# -*- coding: utf-8 -*-
"""Time Warp IX - Worksheet (short answer).pdf — modeled on the Time Warp V worksheet (Letter, Helvetica, 15/9/11 pt)."""
import os, sys, fitz
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "Time Warp IX - Worksheet (short answer).pdf")

doc = fitz.open(); page = doc.new_page(width=612, height=792)
L, R, y = 54, 558, 56
def text(s, size=11, bold=False, dy=None, italic=False):
    global y
    font = "helv" if not bold else "hebo"
    if italic: font = "heit"
    page.insert_text((L, y), s, fontsize=size, fontname=font, color=(0, 0, 0))
    y += dy if dy is not None else size * 1.45
def wrap(s, size=11, bold=False, width=R - L):
    font = "hebo" if bold else "helv"
    words, line = s.split(), ""
    for w in words:
        t = (line + " " + w).strip()
        if fitz.get_text_length(t, fontname=font, fontsize=size) > width:
            text(line, size, bold); line = w
        else: line = t
    if line: text(line, size, bold)
def lines(n, gap=27):
    global y
    for _ in range(n):
        y += gap - 10
        page.draw_line((L, y), (R, y), width=0.7, color=(0.2, 0.2, 0.2))
        y += 10
    y += 4

text("Time Warp IX: Civil Rights  |  Worksheet", 15, True, dy=18)
text("Unit 7: Civil Rights, 1957-1984  |  Short answer", 9, dy=22)
text("Name: ____________________________   Period: _____   Date: ____________", 11, dy=24)
wrap("Play the route your teacher assigns. The right choice is always what REALLY happened. Choose wrong and it is GAME OVER: you start that life over from the beginning, so read carefully and keep count of your restarts. Answer in 2 to 3 sentences, using what happened in the game as your evidence.")
y += 3
text("MY ROUTE (circle one):", 10.5, True, dy=15)
text("Ernest Green      John Lewis      Perry Wallace      Wilbur Jackson      Kathrine Switzer", 10.5, False, dy=20)
text("Number of times I hit GAME OVER and started my life over: ______", 10, dy=16)
wrap("Your answers must be your own. No AI, no Google Lens, no phones, and no copying from another screen or another student. Work that matches an outside source scores zero.", 9, True)
y += 6

wrap("1. What year does the end screen say your route ends? (It is labeled.) What is your person doing in that year?", 11, True)
lines(2)
wrap("2. Name the one decision that changed your route the most, and explain why your person made that choice.", 11, True)
lines(3)
wrap("3. Name one rule or law your person ran into that they had no control over, give its date, and say what they did about it.", 11, True)
lines(3)
wrap("4. Look at the shared timeline at the bottom of the screen. A law changed. Which of the five had to walk through the door before that law meant anything, and what did it cost them? Defend your answer in three sentences, using at least one moment from the timeline.", 11, True)
lines(5)
y += 1
text("Turn this in at the bell. One worksheet per student, even if you play a second route.", 9, dy=14)

doc.save(OUT, garbage=3, deflate=True)
print("wrote", OUT, "pages", len(doc), "bottom y", round(y))
