# Sudoku Solver

A Flask app for standard 9×9 Sudoku. Enter the known digits, leave empty cells blank and choose **Solve puzzle**. To see it in action, choose **Try example** first.

- The board marks repeated digits in a row, column or 3×3 box.
- Green digits show one possible solution. Editing a cell removes the generated digits and keeps your clues.
- Use the arrow keys to navigate, Backspace to erase a digit and **Clear** to reset the board.
- Solving runs on the server. The app does not save puzzles or require a database. Keep JavaScript enabled for the interactive controls.

## Run locally

Tested with Python 3.12. From the repository root, create a virtual environment.

```sh
python -m venv .venv
```

Activate it with `.venv\Scripts\Activate.ps1` in Windows PowerShell or `source .venv/bin/activate` on macOS and Linux. Then run

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python app.py
```

Open [localhost on port 5000](http://127.0.0.1:5000/). Press Ctrl+C in the terminal to stop the development server.

## How solving works

[solver.py](solver.py) models Sudoku as an exact cover problem. Each move occupies a cell and places a digit in its row, column and box. The search picks the constraint with the fewest choices, tries a move, and backtracks if a later constraint has no choices.

The solver stops at the first solution. A sparse puzzle may have several. A limit of 50,000 search nodes bounds the work per request. Reaching that limit leaves the result unknown. The app reports this separately from an impossible puzzle.

[app.py](app.py) validates submissions and renders the board. [test_sudoku.py](test_sudoku.py) checks the solver, forms, error messages and static assets.

## Publish a free demo on Render

1. Use a branch containing [render.yaml](render.yaml). After merging the changes, use `main`.
2. Sign in to the [Render dashboard](https://dashboard.render.com/), choose **New → Blueprint**, and connect this GitHub repository.
3. Select the branch and review the proposed resources. Confirm one **Free** web service and no database, then deploy.
4. Open the assigned `onrender.com` URL. Try the example, solve it, and check that the first row reads `534678912`. Add the verified URL to the GitHub repository's About section.

For manual setup, choose **New → Web Service**, Python 3 and the Free instance. Leave the root directory blank. Use the build and start commands from [render.yaml](render.yaml). The build runs the tests before deployment. Gunicorn serves Flask on Render's assigned port.

The [free plan](https://render.com/docs/free) sleeps after 15 idle minutes and can take about a minute to wake. The workspace shares 750 free instance hours per month. Check usage if hosting other projects. See the [Flask guide](https://render.com/docs/deploy-flask) and [Blueprint guide](https://render.com/docs/infrastructure-as-code).

## Suggested additions, in priority order

1. **Check uniqueness** by continuing until a second solution is found or the remaining search is exhausted.
2. **Paste a puzzle** as an 81-character string, accepting dots or zeros for blanks.
3. **Add hints** that explain one logical move at a time.
4. **Automate browser tests** for keyboard navigation, narrow screens and editing a solved board.
5. **Save progress locally** with an explicit option to forget the puzzle.
