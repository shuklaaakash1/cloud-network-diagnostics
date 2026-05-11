from __future__ import annotations

import click
from tabulate import tabulate

from cnd import aws_vpc


@click.group()
@click.option("--region", envvar="AWS_REGION", help="AWS region (or AWS_REGION).")
@click.pass_context
def cli(ctx: click.Context, region: str | None):
    """Read-only AWS VPC / route utilities."""
    ctx.ensure_object(dict)
    ctx.obj["region"] = region


@cli.group()
def vpc():
    """VPC commands."""
    pass


@vpc.command("list")
@click.pass_context
def vpc_list(ctx: click.Context):
    """List VPCs in the account/region."""
    client = aws_vpc.ec2_client(ctx.find_root().obj.get("region"))
    rows = aws_vpc.list_vpcs(client)
    if not rows:
        click.echo("No VPCs found.")
        return
    click.echo(
        tabulate(
            [list(r.values()) for r in rows],
            headers=["VpcId", "CidrBlock", "IsDefault", "State"],
            tablefmt="github",
        )
    )


@cli.group()
def routes():
    """Route table commands."""
    pass


@routes.command("summarize")
@click.option("--vpc-id", required=True, help="VPC ID to inspect.")
@click.pass_context
def routes_summarize(ctx: click.Context, vpc_id: str):
    """Summarize route tables for a VPC."""
    client = aws_vpc.ec2_client(ctx.find_root().obj.get("region"))
    rows = aws_vpc.summarize_route_tables(client, vpc_id)
    if not rows:
        click.echo("No route tables found for this VPC.")
        return
    click.echo(
        tabulate(
            [[r["RouteTableId"], r["Main"], r["RouteCount"]] for r in rows],
            headers=["RouteTableId", "Main", "RouteCount"],
            tablefmt="github",
        )
    )


def main():
    cli()
