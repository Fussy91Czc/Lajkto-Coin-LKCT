#!/usr/bin/env python3
"""Check a local LKCT pool daemon without sending transactions or blocks."""

import argparse
import getpass
import json
import sys
import urllib.request


GENESIS = "086f98cd1c352bec1064cf57a7f4ede4249b4992e8ff3461cb3e2ca2f80b411c"
ACTIVATION = 100000


def check(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rpc-port", type=int, default=31781)
    parser.add_argument("--rpc-user", help="Digest RPC username. The password is prompted securely.")
    parser.add_argument("--pool-address", help="Also request a block template for this public address.")
    args = parser.parse_args()
    check(1 <= args.rpc_port <= 65535, "Invalid local RPC port")
    endpoint = f"http://127.0.0.1:{args.rpc_port}/json_rpc"
    handlers = [urllib.request.ProxyHandler({})]
    if args.rpc_user:
        passwords = urllib.request.HTTPPasswordMgrWithDefaultRealm()
        passwords.add_password(None, endpoint, args.rpc_user, getpass.getpass("Local daemon RPC password: "))
        handlers.append(urllib.request.HTTPDigestAuthHandler(passwords))
    opener = urllib.request.build_opener(*handlers)

    def rpc(method, params=None):
        body = json.dumps({"jsonrpc": "2.0", "id": "lkct-pool-check",
                           "method": method, "params": params or {}}).encode()
        request = urllib.request.Request(endpoint, body, {"Content-Type": "application/json"})
        with opener.open(request, timeout=15) as response:
            reply = json.load(response)
        result = reply.get("result", {})
        check(not reply.get("error") and result.get("status") == "OK", f"{method} failed: {reply}")
        return result

    initial = rpc("get_info")
    check(initial["nettype"] == "mainnet" and not initial["offline"] and initial["synchronized"],
          "The daemon must be online and synchronized with mainnet")
    genesis = rpc("get_block_header_by_height", {"height": 0})["block_header"]["hash"]
    check(genesis == GENESIS, "The original LKCT mainnet genesis does not match")
    fork = rpc("hard_fork_info", {"version": 17})
    policy = rpc("get_lkct_pq_policy")
    check(fork["earliest_height"] == policy["migration_activation_height"]
          == policy["pq_change_activation_height"] == ACTIVATION and policy["genesis"] == GENESIS,
          "The node does not report the expected LKCT v17 and PQ activation schedule")
    next_height = policy["next_block_height"]
    active = next_height >= ACTIVATION
    check(all(policy[key] is active for key in ("migration_active", "pq_spend_active", "pq_change_active")),
          "PQ rules do not match the next block height")
    result = {"network": "mainnet", "genesis": genesis, "tip": next_height - 1,
              "tip_hash": policy["tip_hash"], "activation_height": ACTIVATION,
              "pq_enabled_for_next_block": active}
    if args.pool_address:
        template = rpc("get_block_template", {"wallet_address": args.pool_address, "reserve_size": 8})
        height = template["height"]
        major_version = int(template["blocktemplate_blob"][:2], 16)
        check(major_version == (17 if height >= ACTIVATION else 16),
              "The mining template has the wrong major version")
        result["template"] = {"height": height, "major_version": major_version,
                              "previous_hash": template["prev_hash"]}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, TypeError, ValueError) as error:
        sys.exit(f"LKCT pool check failed: {error}")
