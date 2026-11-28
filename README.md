# Weekly Expense Tracker

A simple terminal program that helps you plan your weekly spending and check how you did. Each week you enter a plan, and the next week you enter what you actually spent. The program tells you where you saved and where you overspent.

Built with Python as a learning project.

## What it does

- Asks for the week's start date and a planned amount for each category: **food, petrol and milk**.
- The next time you run it, it asks for last week's **actual** amounts for the same categories.
- Shows a summary for that week:
  - saved, overspent or matched for each category, with the amount
  - total planned and total actual
  - an overall message for the week
- Lists all saved weeks with their planned and actual totals. The newest week shows "actual not filled yet" until you run the program again.
- Checks your input: it rejects text and negative numbers and asks again. Zero is allowed.

## How to run

1. Install Python 3 on your computer.
2. Open a terminal in the project folder.
3. Run the tracker file with Python.
4. Follow the prompts. Run it once a week (for example, every Sunday).

## How your data is saved

All weeks are stored in a file called `weeks.json`, which is created in the same folder on the first run. It is loaded automatically on the next run, so your history is kept. This file is not uploaded to GitHub because it holds personal spending data.

## Example flow

1. **Week 1:** enter the date and your planned amounts. The program saves the week.
2. **Week 2:** enter last week's actual amounts. See the summary. Enter the new date and the plan for this week.
3. Repeat every week.

## Limits and future work

- Categories are fixed (food, petrol, milk).
- Showing a full report after four completed weeks is not built yet.
- Planned for later, after learning pandas and charts:
  - summaries such as the biggest expense and spending per month
  - simple charts
  - a text menu

## Author

Priyansh, first-year B.Tech AIML student.
