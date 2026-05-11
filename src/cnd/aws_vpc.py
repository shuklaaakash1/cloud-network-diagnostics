from __future__ import annotations

import boto3


def ec2_client(region: str | None = None):
    kwargs: dict = {}
    if region:
        kwargs["region_name"] = region
    return boto3.client("ec2", **kwargs)


def _primary_cidr(v: dict) -> str:
    assoc = v.get("CidrBlockAssociationSet") or []
    if assoc:
        return assoc[0].get("CidrBlock", "")
    return v.get("CidrBlock") or ""


def list_vpcs(client) -> list[dict]:
    paginator = client.get_paginator("describe_vpcs")
    rows: list[dict] = []
    for page in paginator.paginate():
        for v in page["Vpcs"]:
            rows.append(
                {
                    "VpcId": v["VpcId"],
                    "CidrBlock": _primary_cidr(v),
                    "IsDefault": v.get("IsDefault", False),
                    "State": v.get("State", ""),
                }
            )
    return rows


def summarize_route_tables(client, vpc_id: str) -> list[dict]:
    resp = client.describe_route_tables(Filters=[{"Name": "vpc-id", "Values": [vpc_id]}])
    out: list[dict] = []
    for rt in resp.get("RouteTables", []):
        rt_id = rt["RouteTableId"]
        main = any(a.get("Main") for a in rt.get("Associations", []))
        routes = len(rt.get("Routes", []))
        out.append({"RouteTableId": rt_id, "Main": main, "RouteCount": routes})
    return out
