---
course: david-mackay-information-theory-concepts-research
fundamental_limit: information
review_status: draft_awaiting_meaning_review
claims_allowed: false
---

# Information Theory & Inference From First Principles

> Surprise sets the exact floor on compression, channel noise sets the exact ceiling on reliable speed, and updating beliefs cleanly from clues is the only honest way to reason under uncertainty.

## Surprise Bounds Compression and Noise Bounds Reliable Communication
<!-- section:core -->
*You cannot pack random data tighter than its true unpredictability, nor send messages faster than a noisy wire's capacity — yet smart codes can approach both limits with near-zero errors.*

**The Question:** How tightly can any message be compressed without losing a single bit, and how can noisy wires or radio waves deliver nearly error-free data without repeating every bit ten times?

Information is measured by surprise. Predictable events carry little information and deserve short codes; rare surprising events deserve longer codes. The average surprise of a source sets a hard mathematical floor below which lossless compression is impossible. On the transmission side, noise flips bits along any physical wire or radio link. Rather than blindly repeating every bit, grouping messages into structured error-correcting blocks lets receivers spot and repair flipped bits cleanly at speeds right up to the channel's true noise ceiling.

## Five Whys: From Compressed Files and Noisy Links Down to Information Limits
<!-- section:whys -->
*Five steps from everyday file zipping and cell reception down to exact information laws.*

1. **Why can a plain English book shrink to a fraction of its size while a random list of coin flips cannot?**
   English letters and words follow strong predictable patterns, whereas fair random coin flips carry maximum surprise on every single bit.
2. **Why does giving common symbols shorter codes and rare symbols longer codes save space?**
   Spending fewer bits on symbols that appear constantly lowers the average message length without losing a single detail.
3. **Why is simply repeating every bit three times a wasteful way to fight noise on a wire?**
   Simple repetition slashes usable speed to one-third while still letting frequent errors slip through whenever two of three copies flip.
4. **Why do structured block codes achieve near-zero errors right up to the channel's noise ceiling?**
   Checking overlapping parity rules across long blocks spreads each bit's protection across many neighbors, allowing exact recovery unless noise overwhelms the whole block.
5. **What hard limit sits at the bottom?**
   Information cannot be created from nothing: true entropy fixes the tightest lossless compression, and channel noise fixes the fastest error-free transmission rate.

## Where Information & Inference Rules Hold — and Where They Stop
<!-- section:boundary -->
*The exact limits of compression, error correction, and belief updating.*

- **What Works Today:** Entropy-matched coding, sparse parity error correction, and disciplined probability updates that weigh prior knowledge against fresh noisy evidence.
- **Physical Reality:** A radio receiver decoding a faint deep-space signal recovers crisp images across millions of kilometers because structured block codes repair thousands of noise-flipped bits automatically.
- **Where This Rule Stops:** Pushing transmission above the channel's true capacity forces errors to pile up no matter how clever the code, and lossy compression can only shrink further by throwing away human-unnoticed details.
- **What Would Prove This Wrong:** If a lossless compressor consistently shrank truly uniform random bit strings without expanding other strings, or sent error-free data above a noisy wire's capacity, information theory would fail.

*Draft under human review.*
