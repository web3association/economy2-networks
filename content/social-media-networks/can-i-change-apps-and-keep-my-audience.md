---
description: "Follow the next post, the reply and the old link after a bakery changes its social network provider."
---

# Can I change apps and keep my audience?

Bob moves his bakery to a new social app on Friday. On Saturday he publishes the new opening time. Alice, who followed him years ago, is still using her old app. Can she find the notice among posts from people she follows? If she replies to order a loaf, does Bob receive it?

An app can give Bob a different way to read and publish while leaving his account in precisely the same hands. To leave the company that hosts it, he needs other services to recognise him at his new home. To keep the relationship, Alice must still want to hear from him.

## What has to travel?

When Alice follows the bakery, her service records whose posts she wants. Bob's service must make the next post available to hers. They can do this directly or through an intermediary that collects updates from many publishers. Alice's app decides how to present them.

A **public protocol** can describe how to recognise an account, follow it, share a post with the intended audience, reply, correct a mistake and stop contact. Independent developers can build compatible services. They can share open-source software while offering different ways to find local shops, read news or hold a private conversation.

Try four changes separately.

| Change | What to try afterwards | Who could still prevent it? |
| --- | --- | --- |
| Bob changes app | Publish from the new app and reply from the old one | His host can restrict which apps may connect |
| Bob changes host | Receive the next update in Alice's existing app | Whoever controls the address or the link between the two hosts |
| Bob moves his archive | Open last year's recipe from a bookmark and follow the replies | The old host may still own the address on the bookmark |
| Alice changes feed | Find the bakery through a service of her choice | The only search provider may omit it or demand payment |

Moving an archive solves one of these problems. A list of followers solves even less if Bob can only invite everyone to start again.

## What can move today?

The [ActivityPub standard](https://www.w3.org/TR/2018/REC-activitypub-20180123/) lets independently run servers exchange posts and other activities. That makes it possible for the bakery to use one server and Alice another. They can already communicate before either moves.

Suppose Bob still has access to his old account. In [Mastodon's migration procedure](https://docs.joinmastodon.org/user/moving/), he links the accounts and initiates the move from the old one. Followers can move automatically where their software supports the request. Bob can import lists of his own follows, blocks and mutes. People whose permission he needed to follow them may need to approve him again. He can save an archive, but the move leaves his old posts behind.

Now close the original host without warning. Bob can no longer send that instruction. The [AT Protocol migration guide](https://atproto.com/guides/account-migration) describes a different possibility. If Bob already has independent authority to update where his account is hosted, he can point the same identity at a willing replacement. He still needs a copy of his records and media to restore old material. [Services that distribute posts](https://atproto.com/specs/account) decide independently which accounts they carry.

Different open protocols trade off hostile-exit portability, key recovery, discovery costs and private communication differently:

| Protocol family | How identity works | What survives a hostile host closure? | Main trade-off |
| --- | --- | --- | --- |
| ActivityPub (e.g. Mastodon) | Tied to a server domain | Only an exported archive; automatic follower migration needs the old host's cooperation | Strong local server autonomy, but fragmented global replies and fragile hostile exit |
| AT Protocol (e.g. Bluesky) | Portable decentralised identifier (DID) pointing to a data host | Identity, follower graph and signed post repository can move if Bob controls his recovery key | Full-network relays and app views are costly to run and tend to re-centralise; public-only repositories |
| Nostr | Cryptographic keypair published across independent relays | Posts and audience survive as long as any relay carries Bob's signed events | Trivial multi-homing, but a lost or stolen key cannot be rotated and spam pushes relays towards paid access |
| Federated encrypted messaging (e.g. Matrix) | Server-hosted account with end-to-end encrypted rooms | Room history survives on other members' servers if they remain online | Suited to private communities, not public global discovery |

For a bakery, even an ordinary web address it controls can help. It can publish a new contact there and ask customers to check it. That may suffice for a village shop. A writer whose readers follow thousands of accounts could lose years of work if every reader had to discover the change independently.

## Who authorises a move when the old host is gone?

A host with the last word can obstruct exit. Give the bakery sole control and a lost device or a dispute between business partners could cost it the account. A third party offering recovery could itself become the only route to every audience.

Let users choose a recovery arrangement before they need it. A shop might nominate two partners and an independent provider, with any two able to approve a move. Keep the contacts current, notify the old and new destinations and provide an independent way to contest a mistaken transfer. Two partners could still collude. The delay needed to challenge them could also leave an honest shop unreachable through a weekend. Test both cases. A person without staff should have a simpler supported option.

A change of host and a sale of the bakery are different events. Alice may want to follow the bakers wherever they work, or the shop whoever runs it. Make clear which account she followed and alert her to a change in who controls it. Make withdrawal easy. Keep private correspondence and restricted posts within the permissions the participants gave. Copying a private group to a new operator can require a fresh choice from everyone involved.

## Did the relationship survive?

Suppose the bakery's audience has grown from [80 followers](../introduction/a-simple-worked-example.md) to 100. Before the move five choose to leave. Of the remaining 95 who want updates, 90 receive the next post through their usual service and 80 open it. Five willing readers missed the update. The ten who received it and chose something else may have experienced exactly the service they wanted. Forcing delivery to all 100 would disregard five people's decisions.

Use consenting test accounts to check delivery, replies, old links, corrections and blocks. Repeat after removing the original host. Record lost relationships separately from deliberate refusals and from [choices about what to display](who-decides-what-people-see.md).

For a public network, favour independently operable services, a portable identity and a way to restore the material people are entitled to keep. An association running a private discussion group might prefer a single accountable host if members can collectively replace it and preserve their boundaries. In either case, ask [who can still set the price of reaching others](who-pays-to-keep-the-social-network-open.md) after the move.
