from flask import Flask, render_template, request

from solver import SearchLimit, conflicts, solve

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16384
EXAMPLE = ("53..7...." "6..195..." ".98....6."
           "8...6...3" "4..8.3..1" "7...2...6"
           ".6....28." "...419..5" "....8..79")


@app.route("/", methods=["GET", "POST"])
def index():
    grid = "." * 81
    errors = set()
    answer = None
    message = ""
    status = 200
    if request.method == "POST":
        values = [request.form.getlist(str(i)) for i in range(81)]
        if any(len(v) != 1 or v[0] not in ("", *"123456789") for v in values):
            message = "Submit all 81 cells with one digit from 1 to 9 or a blank."
            status = 400
        else:
            grid = "".join(v[0] or "." for v in values)
            errors = conflicts(grid)
            if errors:
                message = "Check the marked digits. Each row, column and box needs unique digits."
            elif grid == "." * 81:
                message = "Enter some clues or try the example."
            else:
                try:
                    answer = solve(grid)
                    if not answer:
                        message = "No solution fits these clues. Check your entries."
                    elif answer == grid:
                        message = "Your completed grid is correct."
                    else:
                        message = "One solution found. Green digits fill the blanks."
                except SearchLimit:
                    message = "Search limit reached. Check your clues or add more digits."
    return render_template("index.html", grid=grid, answer=answer, errors=errors,
                           message=message, example=EXAMPLE), status


if __name__ == "__main__":
    app.run()
