#!/usr/bin/env python3
"""Command-line interface for ShopperBot."""
import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

from shopperbot import ShopperBot
from config import MIN_PROFIT_MARGIN


console = Console()


@click.group()
def cli():
    """ShopperBot - AI-powered shopping assistant for finding buy/sell opportunities."""
    pass


@cli.command()
@click.argument('query')
@click.option('--max-results', default=10, help='Maximum results per platform')
@click.option('--export', is_flag=True, help='Export results to JSON file')
@click.option('--min-profit', default=MIN_PROFIT_MARGIN, help='Minimum profit margin')
def search(query, max_results, export, min_profit):
    """Search for items and find buy/sell opportunities."""
    console.print(Panel.fit(
        f"🤖 ShopperBot Search",
        subtitle=f"Query: {query}"
    ))
    
    bot = ShopperBot()
    results = bot.search(query, max_results)
    
    # Display results using rich tables
    _display_rich_results(results)
    
    if export:
        bot.export_results(results)


@cli.command()
@click.argument('query')
@click.option('--platform', help='Specific platform to search')
def buy(query, platform):
    """Search for best buy prices only."""
    console.print(f"[bold cyan]🛒 Searching for best buy prices: {query}[/bold cyan]")
    
    bot = ShopperBot()
    
    if platform:
        scraper = bot.scraper_manager.get_scraper(platform)
        if scraper:
            listings = scraper.search_buy(query)
            _display_buy_listings(listings)
        else:
            console.print(f"[red]Platform '{platform}' not found[/red]")
    else:
        results = bot.search(query)
        _display_buy_listings(results.buy_listings)


@cli.command()
@click.argument('query')
def sell(query):
    """Search for best sell prices only."""
    console.print(f"[bold green]💰 Searching for sell prices: {query}[/bold green]")
    
    bot = ShopperBot()
    results = bot.search(query)
    _display_sell_listings(results.sell_listings)


@cli.command()
def platforms():
    """List all available platforms."""
    console.print("[bold]Available Platforms:[/bold]")
    console.print("  • Amazon")
    console.print("  • eBay")
    console.print("  • Walmart")
    console.print("\n[dim]More platforms coming soon![/dim]")


def _display_rich_results(results):
    """Display results using rich formatting."""
    # Summary
    console.print("\n[bold]📊 Summary[/bold]")
    summary_table = Table(show_header=False)
    summary_table.add_row("Buy listings found:", f"[cyan]{len(results.buy_listings)}[/cyan]")
    summary_table.add_row("Sell listings found:", f"[green]{len(results.sell_listings)}[/green]")
    summary_table.add_row("Opportunities found:", f"[yellow]{len(results.opportunities)}[/yellow]")
    console.print(summary_table)
    
    # Best prices
    if results.best_buy_price:
        console.print(f"\n[bold cyan]💵 Best Buy Price: ${results.best_buy_price.total_cost:.2f}[/bold cyan]")
        console.print(f"  Platform: {results.best_buy_price.platform.value.title()}")
        console.print(f"  {results.best_buy_price.title[:80]}")
    
    if results.best_sell_price:
        console.print(f"\n[bold green]💰 Best Sell Price: ${results.best_sell_price.price:.2f}[/bold green]")
        console.print(f"  Platform: {results.best_sell_price.platform.value.title()}")
        console.print(f"  {results.best_sell_price.title[:80]}")
    
    # Opportunities
    if results.opportunities:
        console.print("\n[bold yellow]🎯 Top Opportunities[/bold yellow]")
        opp_table = Table(show_header=True, header_style="bold magenta")
        opp_table.add_column("#", style="dim", width=3)
        opp_table.add_column("Profit", justify="right")
        opp_table.add_column("Buy", justify="right")
        opp_table.add_column("Sell", justify="right")
        opp_table.add_column("Margin %", justify="right")
        
        for i, opp in enumerate(results.opportunities[:10], 1):
            opp_table.add_row(
                str(i),
                f"[green]${opp.profit_margin:.2f}[/green]",
                f"[cyan]${opp.buy_listing.total_cost:.2f}[/cyan]",
                f"[yellow]${opp.sell_listing.price:.2f}[/yellow]",
                f"{opp.profit_percentage:.1f}%"
            )
        
        console.print(opp_table)


def _display_buy_listings(listings):
    """Display buy listings table."""
    if not listings:
        console.print("[yellow]No listings found[/yellow]")
        return
    
    table = Table(show_header=True, header_style="bold cyan")
    table.add_column("Platform", width=12)
    table.add_column("Price", justify="right", width=10)
    table.add_column("Title", width=50)
    
    for listing in sorted(listings, key=lambda x: x.total_cost)[:20]:
        table.add_row(
            listing.platform.value.title(),
            f"${listing.total_cost:.2f}",
            listing.title[:50]
        )
    
    console.print(table)


def _display_sell_listings(listings):
    """Display sell listings table."""
    if not listings:
        console.print("[yellow]No listings found[/yellow]")
        return
    
    table = Table(show_header=True, header_style="bold green")
    table.add_column("Platform", width=12)
    table.add_column("Price", justify="right", width=10)
    table.add_column("Title", width=50)
    
    for listing in sorted(listings, key=lambda x: x.price, reverse=True)[:20]:
        table.add_row(
            listing.platform.value.title(),
            f"${listing.price:.2f}",
            listing.title[:50]
        )
    
    console.print(table)


if __name__ == '__main__':
    cli()
