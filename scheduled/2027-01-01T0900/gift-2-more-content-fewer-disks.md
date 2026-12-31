---
title: "More content. Fewer disks."
description: "What’s better than buying more storage? Discovering you don’t need to."
seoTitle: "Ceph FastEC and Deduplication for Media"
seoDescription: "How erasure coding, FastEC and deduplication in Ceph can help media teams fit more content on the same disks, with a 600 TB worked example."
series: "33Mega Gifts 2027"
pubDate: 2027-01-01
author: "33Mega"
tag: "GIFT #2 / THE GIFT OF CAPACITY"
image: "/media/uploads/2026/12/gift-2-capacity-cover.webp"
imageAlt: "Five 33Mega Gifts for 2027. Gift 2: The Gift of Capacity. A stack of disks rising out of a gift box."
imageWidth: 1600
imageHeight: 900
---

What’s better than buying more storage? Discovering you don’t need to.

Two developments in [open-source storage](/atom/object/) have caught our eye at 33Mega as we head into 2027.

## Faster, more efficient erasure coding

Erasure coding (EC) has long been one of our favourite ways to protect media content efficiently.

Take 600 TB of raw disk capacity. Two-way mirroring leaves you with around 300 TB for content. With [4+2 erasure coding](https://docs.ceph.com/en/latest/rados/operations/erasure-code/), that rises to around 400 TB. Both figures are before overheads and operational headroom.

The traditional compromise? Performance.

With FastEC enabled, Ceph can read just the pieces it needs and handle small writes without rewriting a whole stripe of data. It also eliminates wasted space from padding. That’s particularly useful when you’ve got thousands of small files alongside your camera originals.

## Deduplication is coming

Our technology partners are targeting Q1 2027 for the general release of deduplication, for both replicated and erasure-coded pools where it is selected.

This can be essential if you have identical originals, graphics packages and media assets copied across multiple workspaces. Deduplication allows those copies to share physical storage whilst remaining independently accessible.

How much can you save? That depends entirely on your workflow – for some this will not benefit, but for those who have duplicate assets in their projects it can be a game-changer.

More content on the same hardware. Fewer disks to buy, power, cool and maintain.

That’s our second gift for Q1 2027.

**Spend on content. Not on storage.**
