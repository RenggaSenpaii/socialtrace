import typer

from typing import Optional

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

from checker import (
    check_username
)

from reports.html_report import (
    export_html_report
)

app = typer.Typer(
    no_args_is_help=True
)

console = Console()


@app.command()
def search(
    username: str,
    output: Optional[str] = typer.Option(
        None,
        "--output",
        "-o"
    )
):

    console.print(
        f"\n[bold cyan]SocialTrace Username Enumeration[/bold cyan]\n"
    )

    results = check_username(
        username
    )

    table = Table(
        show_header=True,
        header_style="bold cyan",
        expand=True,
        show_lines=True
    )

    table.add_column(
        "Platform",
        style="yellow"
    )

    table.add_column(
        "Status"
    )

    table.add_column(
        "Profile URL",
        overflow="fold"
    )

    found_accounts = []

    for row in results:

        if row["status"] == "FOUND":

            status = "[bold green]FOUND[/bold green]"

            found_accounts.append(
                row["site"]
            )

        elif row["status"] == "NOT FOUND":

            status = "[bold red]NOT FOUND[/bold red]"

        else:

            status = "[bold yellow]ERROR[/bold yellow]"

        table.add_row(

            row["site"],
            status,
            row["profile"]
        )

    console.print(table)

    if found_accounts:

        discovered = "\n".join(

            found_accounts
        )

        console.print(

            Panel(
                discovered,
                title="Discovered Profiles",
                border_style="green"
            )
        )

    else:

        console.print(

            Panel(
                "No discovered profiles found",
                title="Discovered Profiles",
                border_style="red"
            )
        )

    if output:

        export_html_report(
            output,
            username,
            results
        )

        console.print(
            f"\n[bold green][+] Report saved to {output}[/bold green]"
        )


if __name__ == "__main__":
    app()