import boto3
import pytest
from moto import mock_aws

from cnd import aws_vpc


@pytest.fixture
def aws_region():
    return "ap-south-1"


@mock_aws
def test_list_vpcs_includes_created(aws_region):
    ec2 = boto3.client("ec2", region_name=aws_region)
    vpc_id = ec2.create_vpc(CidrBlock="10.1.0.0/16")["Vpc"]["VpcId"]
    client = aws_vpc.ec2_client(aws_region)
    rows = aws_vpc.list_vpcs(client)
    match = [r for r in rows if r["VpcId"] == vpc_id]
    assert len(match) == 1
    assert match[0]["CidrBlock"] == "10.1.0.0/16"
    assert match[0]["IsDefault"] is False


@mock_aws
def test_summarize_route_tables(aws_region):
    ec2 = boto3.client("ec2", region_name=aws_region)
    vpc_id = ec2.create_vpc(CidrBlock="10.2.0.0/16")["Vpc"]["VpcId"]
    client = aws_vpc.ec2_client(aws_region)
    rows = aws_vpc.summarize_route_tables(client, vpc_id)
    assert len(rows) >= 1
    assert any(r["Main"] for r in rows)
