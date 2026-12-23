# Sudoku Solver

Enter a Sudoku puzzle and click **Solve puzzle** to fill in the blanks. To try it without typing in a whole puzzle, click **Try example** first.

The numbers you entered stay dark. The solver's answers appear in green. If you spot a typo, edit the cell and the green answers will disappear so you can solve again. **Clear** empties the board.

## Run it locally

Clone the repository and open the project folder. These commands use Python 3.12 and PowerShell on Windows.

```powershell
git clone https://github.com/Dhruvgar2043/Sudoku-Solver.git
cd Sudoku-Solver
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

On macOS or Linux, run these commands from the project folder after cloning.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open [localhost:5000](http://127.0.0.1:5000/) in your browser. Press Ctrl+C in the terminal to stop the server.

## How it works

[app.py](app.py) handles two requests at the same address. A GET displays the empty board. A POST reads the 81 cells, checks the entries and sends the puzzle to [solver.py](solver.py). The app keeps no puzzle history and needs no database.

The solver reads the board from left to right, one row at a time. A dot means a blank. For example, the first row of the sample puzzle starts as `53..7....` and solves to `534678912`.

Each placement has to satisfy four rules. It must fill an empty cell and use the digit exactly once in its row, column and 3×3 box. The solver uses Algorithm X to pick the rule with the fewest remaining options. If a choice leads to a dead end, it undoes that choice and tries another.

The solver returns the first solution it finds. A puzzle may have more than one. If the search reaches its limit of 50,000 nodes, the app says so and leaves the puzzle open for editing.

## Tests

Run the [test suite](test_sudoku.py) from the project folder.

- Windows PowerShell — `.\.venv\Scripts\python.exe -m unittest -v`
- macOS or Linux with the virtual environment active — `python -m unittest -v`

The tests cover known solutions, conflicting clues, impossible puzzles, invalid submissions and the search limit.

## Hosting on Render

In the [Render dashboard](https://dashboard.render.com/), choose **New → Blueprint** and connect this repository on `main`. Review the single free web service defined in [render.yaml](render.yaml) before deploying.

The build installs the dependencies and runs the tests. Gunicorn then serves the Flask app. Open the URL Render assigns and solve the example to check the deployment. The [free service](https://render.com/docs/free) may take a minute to wake up after a period of inactivity.
