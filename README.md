# Networks

[Networks](gitbook/README.md) examines how people can pay one another and transfer rights through services they can afford, challenge and replace. The [contents](gitbook/SUMMARY.md) give the reading order. The [bakery comparison](gitbook/evidence-and-adoption/a-decision-for-the-bakeries.md) compares five ways to pay per order with weekly settlement over four years.

## Checking a change

Edit the Markdown and assets in [gitbook](gitbook/). The corresponding Mintlify pages, images and navigation are generated and kept alongside the sources.

Use Python 3.11 and [this revision of the shared tools](https://github.com/web3association/docs-tooling/tree/1a983842fdda6045a86e7a2ab9cd3655418b7783). From the root of this repository, pass the path to that checkout.

```sh
python3.11 scripts/check.py /path/to/docs-tooling
```

This checks the generated files, Markdown spacing and MDX conventions. After editing a source, add `--sync` to regenerate the corresponding files and repeat the checks. Review both formats before committing. The [checker](scripts/check.py) supplies the Networks section names to the converter locally and leaves the shared tools unchanged.

## Addresses

The Web3 chapters retain their paths within the network sections. Before changing the host of a chapter, check links to the earlier Money address and the new address, including links to sections. Keep the earlier route available until the replacement works.
