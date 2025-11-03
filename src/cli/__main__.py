import typer

app = typer.Typer(help="Python Vibe CLI")

@app.command()
def hello(name: str = "world"):
    """Say hello."""
    typer.echo(f"hello, {name}")

if __name__ == "__main__":
    app()
