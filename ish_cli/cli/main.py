import click

@click.group()
def cli():
    """iSH-CLI: A local AI coding agent for iOS."""
    pass

@cli.command()
def chat():
    """Interactive conversation mode."""
    click.echo("Entering chat mode...")

if __name__ == "__main__":
    cli()
