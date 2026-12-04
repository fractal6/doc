---
title: "Developer FAQ: self-hosting backup and troubleshooting"
description: Developer FAQ for self-hosted Fractale. Back up and import the Dgraph database, free a port already in use, and fix a Webpack syntax error.
---

## **Backup your data**

Set **your endpoint** (host and port) and **the destination** of the backup in this command:

```
curl --request POST \
    --url http://localhost:8080/admin \
    --header 'content-type: application/json' \
    --data '{"query":"mutation {\n  export(input: {format: \"rdf\"\n destination: \"/home/admin/src/db/exports/\"\n}) {\n response {\n message\n code\n }\n }\n}"}'
```

## **Import data from a backup**


> Run this from the repo that contains the dgraph binary (usually `fractal6/`).

Set **your endpoint** (host and port) and **the destination** where the backup lives (`exports/` here) in this command:

    ./dgraph live -f exports/*.rdf.* -s exports/*.schema.* -C -a 127.0.0.1:9080 -z 127.0.0.1:5080

## **Port 8080 (or other) is already taken ?**

> Note: if you change the port of a running instance, back up your data and reimport it to avoid network issues.

To change the default ports used by [Dgraph](https://dgraph.io/docs/deploy/security/ports-usage/) (9080, 8080, 7080, 5080):

- Change the `port_offset` in **both** config files `config-zero.yml` and `config-alpha.yml` (Dgraph adds the value you choose to each port).
- Use the same `port_offset` value in both files; otherwise Dgraph reports unreachable nodes.
- Add the same offset to the port values of `my` and `zero` (in both Dgraph configuration files) and to `port_graphql` and `port_grpc` in the [backend](https://github.com/fractal6/fractal6.go) configuration file `config.toml`.

Note: if you change the port after Dgraph has already run, you may need to remove or change the data path (`_data`).


## **Webpack error 'SyntaxError: Unexpected token ;' ?**

Update node to version v14.15 or newer (required by [webpack-cli](https://webpack.js.org/api/cli/)).

