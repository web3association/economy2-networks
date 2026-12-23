# Networks

[Networks](content/overview.md) examines how people can use shared digital infrastructure, change providers and prevent a few owners from controlling access to everyone else. The [contents](navigation.md) give the reading order.

Follow [a bakery changing apps](content/introduction/a-simple-worked-example.md) or choose [social media](content/social-media-networks/can-i-change-apps-and-keep-my-audience.md), [commerce](content/commerce-networks/can-one-listing-reach-many-shopfronts.md), [payments and transferable rights](content/how-transfers-work/when-can-the-baker-spend-the-money.md), [computing](content/distributed-computing/can-a-different-provider-finish-the-job.md) or [storage](content/distributed-storage/will-the-archive-be-there-when-i-need-it.md). Compare [what these services share](content/understanding-networks/what-do-different-networks-need-to-share.md) and [when to change the arrangement](content/evidence-and-adoption/which-network-should-we-choose.md).

The [ownership comparison](content/choosing-a-network/can-ownership-pay-for-more-ownership.md) tests whether passive returns can finance further acquisitions. The [network budget](content/web3-network-coins/can-a-coin-keep-the-service-running.md) and [worked loans](content/web3-network-coins/recommended-demurrage-implementation.md#can-two-losses-leave-a-gain) trace what suppliers, borrowers and the treasury keep. The [bakery comparison](content/evidence-and-adoption/a-decision-for-the-bakeries.md) tests five ways to pay per order and [five payment schedules](content/evidence-and-adoption/when-should-the-bakeries-pay.md) over four years.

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

The [layout settings](publishing/gitbook/layout.json) preserve the earlier group addresses for access, transfers and network coins. Pages that moved between groups can have a different address in the generated sites even where their source files have stayed in place. Check the exported navigation and links to sections before moving references from Money, especially the separate group for holding charges.
