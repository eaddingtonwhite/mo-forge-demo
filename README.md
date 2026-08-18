# mo-forge-demo

A small Python service used to demonstrate the **mo SDK** driving the Forge Dispatch
agent loop: triage → worker → reviewer.

[![CI](https://github.com/eaddingtonwhite/mo-forge-demo/actions/workflows/test.yml/badge.svg)](https://github.com/eaddingtonwhite/mo-forge-demo/actions/workflows/test.yml)

## What it does

`src/cart.py` prices a shopping cart: line items, a percentage discount, and sales tax.

## Running the tests

```bash
python3 -m pytest tests/
```
