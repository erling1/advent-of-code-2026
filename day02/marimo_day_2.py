import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _():
    return


@app.cell
def _():
    input = "input.txt"

    with open(input) as f:
        file = f.read()[:-1]


    return (file,)


@app.cell
def _(file):
    file


@app.cell
def _(steps):
    steps("o", "o")


@app.cell
def _(file):
    file 

    #part 2
    # rybryb → rrbbyy


    def steps(current, target): 

        pattern = "roygbv"

        if current == target: 
            return len(pattern)
        else:
            return (pattern.index(target) - pattern.index(current)) % (len(pattern))


    count = 0 

    current_letter = 'r'

    for letter in file:

        count += steps(current_letter, letter)

        current_letter = letter 
   

    print(count)

    
    
    
    return (steps,)


@app.cell
def _():





    return


if __name__ == "__main__":
    app.run()
