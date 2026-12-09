# MIS203 - Basic Programming

**Name:** Murad Mammedzada<br>
**Student Number:** 2304109915<br>
**Department:** MIS-3<br>
**Course Name:** MIS 203 - Basic Programming<br><br><br>

## **Week 01 - AI Tool Note**
**AI Tool Used:** Claude Fable 5.1 <br>
**Prompt Used:**<br>
"Write a simple Python program for a beginner programming assignment. 

**What did you change?:** Added a function that creates a .txt file on the desktop of the user after entering all the information asked in survey and added comment lines inside the code<br>
_**UPDATE:** Chaneged the code so it creates only one .CSV sheet and saves all the data orgonized in one path_<br><br><br>

## **Week 02 - AI Tool Note**
**AI Tool Used:** Claude Fable 5.1 <br>
**Prompt Used:** Create a Python program which asks user for his/her name and grade, then prints out their result according to the results table using "if", "elif" and "else"<br><br>
**What did you change?** Added the same feature as in my last assignment with creating .csv file on desktop of the user with their name, score and grade. Wrote this script last year and still use it for this kind of job<br><br>
**What does break do in your program?** "break" is only used once to fully stop 'while True' loop when user types "q" and initially starts the creation of "results.csv" file<br><br><br>


## **Week 03 - AI Tool Note**
**AI Tool Used:** Claude Fable 5.1 <br>
**Prompt Used:** Create a Python script that asks for customers name, age, day of the week and if the customer is a student or not. Then, using the given table of discounts, calculate the final price of the movie ticket<br><br>
**What did you change?** Added the same custom script that I used before. When the user writes 'q' in console code stops and summary prints as a single .csv file on the desktop of the user <br><br>
**Tests:** <br>
*Test 1: Murad, age 24, weekday, student yes → 140.00 TRY (Student)*<br>
*Test 2: Ruzgar, age 65, weekday, student yes → 100.00 TRY (Senior)*<br>
*Test 3: Melek, age 12, weekend, student yes → 150.00 TRY (Child)*<br><br>
**Why does the order of the rules matter?** The order of discount rules matters to avoid client getting unfair price. For example, if a 4 year old student (idk how it's possible but let's pretend) buys a ticket, without any order he/she could get a student price even though, she can apply to a free ticket due to his/her age. The strict order of discount rules helps us to avoid these kind of situations<br><br><br>


## **Week 04 - AI Tool Note**
**AI Tool Used:** Claude Fable 5.1 <br>
**Prompt Used:** Make a simple neon-style dodge game in Python using pygame and random. A ship at the bottom moves left and right with the arrow keys, pink blocks fall from the top and get faster over time, and touching one shows "GAME OVER" with Space to retry. Show the score and best score, add a scrolling starfield and retro scanlines, and keep it in one file with no classes<br><br>
**What did you change?** Added comment lines explaining what certain parts of code does and how to change game settings<br><br>
**How to run the game:**<br>
*1. Run CMD as administrator and run command "**pip install pygame-ce**" (for python version 3.14 and higher)*<br>
*2. Double-click and open "**neon_dodger.py**" file*<br>
*3. If double-click doesn't work, just run "**python neon_dodger.py**" in CMD from the "week04" folder*<br><br>
**Controls:** Left/Right arrows or A/D to move, Space to retry after a crash, Esc to quit.<br><br><br>


## **Week 08 - AI Tool Note**
**AI Tool Used:** Claude Opus 5.5 <br>
**What did you change?** Used my own menu with 8 products instead of the example one. Also made main.py remove the "|" symbol from customer names, because it would break the format of orders.txt<br><br>
**Tests:** <br>
*Test 1: Test300, C03 (Mocha, 100.00) x 3 → Subtotal 300.00, Discount 30.00, Total 270.00 (exactly 300 gets the discount). Test295, C01 + F01 + C03 → Subtotal 295.00, Discount 0.00, Total 295.00*<br>
*Test 2: wrong input in an order: quantity "abc" → "Enter a whole number.", code "x99" → "Unknown code.", quantity 0 → "Quantity must be at least 1." (no crash)*<br>
*Test 3: closed the program and ran it again → menu shows the new stock, history and report still show Ali's and Zeynep's orders from the first run*<br><br>
**Why three files?** cafe.py has the classes, so it only knows what a menu item and an order are and how the prices are calculated. storage.py only reads and writes the text files, and main.py only talks to the user (menu, input, printing). If everything was in one long file it would be hard to find things, and changing one part could break another part, for example if I change the file format I only need to touch storage.py<br><br><br>
