"""CLI for newtron."""

import typer

app = typer.Typer(
    name="newtron",
    help="Next Generation Transient Observations for Newbies",
    no_args_is_help=True,
)


@app.callback()
def callback() -> None:
    """Next Generation Transient Observations for Newbies"""
    pass


__all__ = ["app"]
