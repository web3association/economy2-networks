# Networks

[Networks](content/overview.md) examines how people can pay one another and transfer rights through services they can afford, challenge and replace. The [contents](navigation.md) give the reading order. For a first reading, follow [a £2 payment](content/how-transfers-work/when-can-the-baker-spend-the-money.md) or [a warehouse receipt](content/how-transfers-work/who-can-collect-the-flour.md) through to the [choice of network](content/evidence-and-adoption/which-network-should-we-choose.md).

The [ownership comparison](content/choosing-a-network/can-ownership-pay-for-more-ownership.md) tests whether passive returns can finance further acquisitions. The [worked loans](content/web3-network-coins/recommended-demurrage-implementation.md#can-two-losses-leave-a-gain) trace what the lender, borrower and treasury keep. The [bakery comparison](content/evidence-and-adoption/a-decision-for-the-bakeries.md) tests five ways to pay per order and [four payment schedules](content/evidence-and-adoption/when-should-the-bakeries-pay.md) over four years.

## Editing

- Edit Markdown on a branch from `main`. Link to neighbouring pages by
  relative path including the `.md` extension.
- List each page once in `navigation.md` with its H1 as the label.
- Put images in `assets/images/` and reference them using relative Markdown
  image links. Include alternative text for informative images.
- Separate paragraphs and headings with an empty line. The exporter adds
  GitBook spacers and maps `overview.md` to the GitBook `README.md`.
- Keep redirects, branding and site settings in `publishing/`. Mintlify
  navigation is generated from the table of contents.

## Checking both sites

The pull request workflow checks navigation, relative page links, images,
GitBook spacing and Mintlify generation and style. Download the `published-sites`
artifact to inspect both complete outputs, including GitBook's hidden files.

To build locally, use Python 3.11 and a checkout of
[docs-tooling](https://github.com/web3association/docs-tooling) at the
revision pinned in [the workflow](.github/workflows/docs-check.yml).
Choose an output directory that does not already exist.

```sh
python3.11 /path/to/docs-tooling/build_sites.py build
```

## Publishing

After a successful build on `main`, GitHub Actions pushes changed outputs
together to `publish/gitbook` and `publish/mintlify`. Each generated commit
records its source revision. The workflow can also be run manually on `main`.
Use the root of each branch as the corresponding site's publishing directory.

Keep both branches output-only. Disable edits from the hosted editors.
A branch tip with an unexpected commit subject stops publication so that
any external edits can be reviewed and reconciled with the Markdown source.

## Addresses

The Web3 chapters retain their paths within the network sections. Before changing the host of a chapter, check links to the earlier Money address and the new address, including links to sections. Keep the earlier route available until the replacement works.
