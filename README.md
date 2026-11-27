# Business Management Dashboard

## Project Description

My project is a Business Management Dashboard. It consists of a program that helps small businesses understand their financial status using graphs and numbers. The main objective is to make the information easy to understand and allow business owners and employees to make adjustments based on the results.

The program can be used to analyze data from days, weeks, months, or years. This dashboard helps businesses make better and faster decisions.

## Project Objectives

The objectives of this project are to organize financial numbers in an effective and easy way for business owners and employees. The second objective is to help improve the financial status of businesses that use the dashboard by providing information to make better decisions. Our third objective is to test the dashboard and, in the future, add new functions to create a more complete program.


## Features

1. Calculate the profit margin: The program calculates the profit margin based on sales and expenses.

2. Save data: The program saves the data that was introduced by the user.

3. Business history: The program is able to show and save a history of different periods, such as weeks, months, or years.

4. Generate PDF reports: The program creates a PDF document that displays graphs and a table with the values introduced.

5. Analyze financial results: The program can determine the best period and the worst period, each one with its corresponding profit, and also identify the periods with losses.

## How It Works

When the user runs the program, a menu with five options appears. The first one is "Register or update a period" (here the user can register a new period or update the numbers of a previous period). The second one is "View business history" (here the user can see the sales, expenses, orders, pending tasks, operational problems, profit, profit margin, financial situation, and operational status). The third one is "Analyze financial results" (here the program displays a summary of all the periods, including totals, averages, the best period, and the worst period). The fourth one is "Generate PDF financial report" (here the program generates a PDF with graphs and numbers from each period). The fifth one is "Exit" (here the user can exit the program).

## Technologies Used

The main programming language used in this project is Python. I used an external library called Matplotlib, which helped me represent the numbers provided by the user through graphs and allowed me to create the PDF report. I used file handling to save and recover information about the financial data. Also, I used lists and matrices to store and analyze the periods provided by the user. Moreover, I used functions that were very important for the mathematical calculations and for processing matrices and lists. Finally, I used loops and conditionals to go through the information and make decisions based on the results.

## How to Run

1. Download the Python file `BusinessDashboard.py` from GitHub.

2. Open the terminal (Command Prompt or PowerShell) and navigate to the folder where the Python file is saved using the cd command.

3. Install Matplotlib using the following command:

   `python -m pip install matplotlib`

4. Run the program using the following command:

   `python BusinessDashboard.py`

5. Select an option from the menu to start using the dashboard.

## Future Improvements

Future improvements for the dashboard could be to add more financial indicators. Another improvement could be to include a system for the storage and management of materials in a business. Also, adding colors to the different indicators would help users understand the results. For example, if the status is good, the color will be green; if it is pending, the color will be yellow; and if it is incomplete, the color will be red. In addition, it would be good to allow the user to export different types of reports.


This project was developed as part of my Python programming course.

