#!/usr/bin/env python3
"""Build, validate, render, audit, and index 6 source-pinned Why-Ladder + MML packets for David MacKay ITILA."""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "analysis" / "why-ladder"


def sha256_file(rel: str) -> str:
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()


PACKETS = [
    {
        "slug": "source-coding-typical-set",
        "title": "Shannon's Source Coding Theorem & the Typical Set",
        "source": "raw-material/ch04-source-coding.txt",
        "why_ladder": {
            "what_changed": "Compress long blocks of N independent symbols by indexing only the tiny high-probability Typical Set (size ~2^(N*H(X))) instead of assigning equal fixed bits to all possible strings.",
            "why_it_helps": "Almost all probability mass concentrates inside ~2^(N*H(X)) typical strings, so N*H(X) bits suffice to label them with vanishing error while fewer than N*H(X) bits necessarily suffer high error.",
            "why_that_matters": "Establishes the hard information floor H(X) bits per symbol below which lossless compression is mathematically impossible.",
            "fundamental_limit": "information",
            "simple_picture": "Assigning short locker numbers only to the regular daily visitors who actually show up 99.9% of the time saves building millions of lockers for rare strangers.",
            "disproof_test": "If a lossless compressor consistently compressed N independent biased coin flips to fewer than N*H(p) bits with vanishing failure probability, Shannon's source coding floor would be refuted."
        },
        "mml": {
            "question_and_purpose": "Why is there an exact lower limit on how small you can shrink a file without losing information?",
            "everyday_words": ["club", "common", "label", "floor", "shrink"],
            "layer_1_plain_answer": "In a long stream of random outcomes, almost every outcome you ever see belongs to a small common club of typical sequences. Giving short labels only to that common club lets you shrink the file right down to its average surprise per symbol. Trying to shrink below that floor runs out of distinct labels and forces collisions.",
            "answer_changing_condition": "If you only compress one short symbol at a time instead of long blocks, integer bit rounding adds overhead above the floor.",
            "familiar_situation": "A dictionary assigns short page numbers only to real English words rather than reserving pages for every random jumble of letters.",
            "what_analogy_does_not_preserve": "English words follow human spelling rules, whereas the typical set emerges purely from probability concentration on long independent sequences.",
            "transfer": {
                "unfamiliar_puzzle": "A vendor claims a lossless compressor can shrink any random 1-megabyte file of fair coin flips down to 500 kilobytes. Why is this mathematically impossible?",
                "same_mechanism_note": "Fair coin flips have entropy H = 1 bit per flip, so all 2^N strings are equally likely; there are not enough 500-KB labels to assign a unique code to every 1-MB input."
            },
            "rubric": {
                "strong": "Invokes Shannon's source coding floor (H = 1 bit/flip) and pigeonhole counting: fewer bits mean fewer unique labels than equiprobable inputs.",
                "partial": "Says random noise cannot be compressed, without linking it to entropy H(X) or distinct label counting.",
                "misconception": "Thinks a clever neural network compressor could discover hidden patterns in truly fair independent coin flips."
            },
            "precise_terms": [
                {"term": "Shannon Entropy H(X)", "plain_meaning": "The average surprise per symbol setting the exact bit floor for lossless shrinking."},
                {"term": "Typical Set", "plain_meaning": "The small common club of long sequences that holds nearly all the probability mass."}
            ],
            "evidence": {
                "source_spans": ["raw-material/ch04-source-coding.txt (MacKay Ch 4: The Source Coding Theorem, bent-coin typical set, essential bit content)"],
                "evidence_boundaries": "MacKay Chapter 4 proves the asymptotic block-coding limit for i.i.d. sources; finite-length compression incurs non-zero overhead.",
                "verification_script": "none"
            }
        }
    },
    {
        "slug": "kraft-inequality-huffman-codes",
        "title": "Symbol Codes, Kraft's Inequality & Huffman Optimal Trees",
        "source": "raw-material/ch05-symbol-codes.txt",
        "why_ladder": {
            "what_changed": "Assign variable-length prefix-free binary codewords obeying Kraft's budget sum(2^-l_i) <= 1 via Huffman's bottom-up merging of the two least-probable symbols.",
            "why_it_helps": "Prefix-free codes decode instantaneously without separators, Kraft's inequality prices every short codeword by the tree budget it consumes, and Huffman matches lengths to log2(1/p_i) within 1 bit of entropy.",
            "why_that_matters": "Tightens the information encoding budget to H(X) <= L < H(X) + 1 bit per symbol while showing why stream/arithmetic codes beat integer-bit symbol codes.",
            "fundamental_limit": "information",
            "simple_picture": "Every short branch you claim on a binary decision tree blocks off an entire subtree below it, so you spend short branches only on the most frequent messages.",
            "disproof_test": "If a uniquely decodable binary code had lengths satisfying sum(2^-l_i) > 1, Kraft's inequality would be violated."
        },
        "mml": {
            "question_and_purpose": "How do you assign shorter codes to common letters without the receiver ever getting confused where one letter ends and the next begins?",
            "everyday_words": ["short", "tree", "budget", "start", "rarity"],
            "layer_1_plain_answer": "If no code is the start of another code, the receiver knows instantly when each symbol ends. Every short code spends a large slice of your fixed tree budget, leaving fewer branches for other symbols. Merging the two rarest symbols first builds the cheapest tree, matching code length closely to symbol rarity.",
            "answer_changing_condition": "When one symbol happens 99% of the time, giving it a whole 1-bit symbol code wastes almost a full bit per symbol; stream coding fixes that integer rounding.",
            "familiar_situation": "Area codes and emergency numbers like 911 never appear as the start of any normal seven-digit phone number so the switchboard connects immediately.",
            "what_analogy_does_not_preserve": "Phone numbers are chosen for human memory and geography, whereas Huffman trees dynamically minimize expected bit length from exact symbol probabilities.",
            "transfer": {
                "unfamiliar_puzzle": "A telemetry link sends status 'OK' 95% of the time and 'ERR' 5% of the time. Why does a single-symbol Huffman code still cost 1 full bit per message even though entropy is only 0.29 bits?",
                "same_mechanism_note": "Symbol codes must spend at least 1 whole integer bit per symbol; reaching the 0.29-bit entropy floor requires blocking multiple symbols or using a stream/arithmetic code."
            },
            "rubric": {
                "strong": "Explains the 1-bit integer-length floor of single-symbol prefix codes (H <= L < H+1) and recommends block or arithmetic/stream coding.",
                "partial": "Notes that 'OK' still takes 1 bit, without connecting it to the integer-length overhead or stream coding.",
                "misconception": "Assumes Huffman coding always equals exact entropy H(X) on every source."
            },
            "precise_terms": [
                {"term": "Kraft Inequality", "plain_meaning": "The fixed tree budget sum(2^-l_i) <= 1 governing how many short prefix-free codes can coexist."},
                {"term": "Huffman Coding", "plain_meaning": "Building the shortest prefix-free tree by repeatedly merging the two rarest symbols."}
            ],
            "evidence": {
                "source_spans": ["raw-material/ch05-symbol-codes.txt (MacKay Ch 5: Symbol codes, supermarket/Kraft budget, Gibbs inequality, Huffman optimality)"],
                "evidence_boundaries": "MacKay Chapter 5 proves Huffman optimality among symbol codes and notes its up-to-1-bit integer rounding penalty when probabilities are skewed.",
                "verification_script": "none"
            }
        }
    },
    {
        "slug": "noisy-channel-coding-theorem",
        "title": "Shannon's Noisy-Channel Coding Theorem & Channel Capacity",
        "source": "raw-material/ch10-noisy-channel.txt",
        "why_ladder": {
            "what_changed": "Encode blocks of K message bits into long N-bit codewords spaced far apart in Hamming/signal space instead of simply repeating each bit multiple times.",
            "why_it_helps": "Simple repetition forces communication rate to zero as error approaches zero, whereas block coding packs non-overlapping noise spheres up to channel capacity C = max I(X;Y) with arbitrarily tiny error.",
            "why_that_matters": "Proves reliable communication over noisy links is limited only by the information capacity C, not by zero-rate repetition tradeoffs.",
            "fundamental_limit": "information",
            "simple_picture": "Repeating every word ten times slows a conversation to a crawl; choosing distinct long code phrases that sound nothing alike lets you speak fast and still recover every word through static.",
            "disproof_test": "If reliable communication with vanishing error were possible at a rate strictly greater than channel capacity C = max I(X;Y), Shannon's noisy-channel converse would be refuted."
        },
        "mml": {
            "question_and_purpose": "Can you send messages with almost zero mistakes over a noisy wire without slowing your speed all the way down to zero?",
            "everyday_words": ["noise", "block", "bubble", "rate", "wall"],
            "layer_1_plain_answer": "Repeating every single bit cuts errors, but drags your sending rate toward zero. Instead, grouping bits into long blocks lets you space valid codewords far apart so their noise bubbles never overlap. Up to a hard speed wall called capacity, you can communicate with almost zero errors at a steady positive rate. Above that wall, noise bubbles must collide.",
            "answer_changing_condition": "If you are only allowed very short messages with tiny delay, noise bubbles fluctuate more and you cannot reach full capacity cleanly.",
            "familiar_situation": "Pilots say 'Alpha, Bravo, Charlie' instead of 'A, B, C' over static-filled radio because longer distinct words stay separated even when crackle blurs one syllable.",
            "what_analogy_does_not_preserve": "The phonetic alphabet uses short fixed words for human ears, whereas capacity-approaching codes pack exponentially many high-dimensional block codewords.",
            "transfer": {
                "unfamiliar_puzzle": "A deep-space probe has a noisy radio link with capacity 0.5 bits per pulse. An engineer tries using a 5x repetition code (rate 0.2) and still sees errors, then suggests 50x repetition. Why is long block coding strictly superior?",
                "same_mechanism_note": "Repetition drives rate to zero to suppress errors, whereas long block codes (like LDPC) achieve near-zero error at rates approaching the full 0.5-bit capacity."
            },
            "rubric": {
                "strong": "Contrasts repetition's vanishing rate against long block codes packing disjoint noise spheres up to channel capacity C = 0.5.",
                "partial": "Says block codes are better than repetition, without naming channel capacity C or non-overlapping noise spheres.",
                "misconception": "Believes zero-error transmission over a noisy link always requires reducing rate toward zero."
            },
            "precise_terms": [
                {"term": "Channel Capacity C = max I(X;Y)", "plain_meaning": "The exact speed wall in bits per channel use below which nearly error-free coding exists."},
                {"term": "Sphere-Packing / Typical Noise Bubbles", "plain_meaning": "Spacing long codewords apart so random channel flips stay inside non-overlapping zones."}
            ],
            "evidence": {
                "source_spans": ["raw-material/ch10-noisy-channel.txt (MacKay Ch 10: Noisy-Channel Coding Theorem, random coding proof, joint typicality, capacity C)"],
                "evidence_boundaries": "MacKay Chapter 10 proves existence via random block codes at large block length N; practical low-complexity decoding requires structured sparse codes (Ch 47).",
                "verification_script": "none"
            }
        }
    },
    {
        "slug": "bayesian-occams-razor-model-comparison",
        "title": "Bayesian Model Comparison & Automatic Occam's Razor",
        "source": "raw-material/ch28-occams-razor.txt",
        "why_ladder": {
            "what_changed": "Rank competing hypotheses by marginal likelihood (evidence integral P(D|H) = integral P(D|w,H) P(w|H) dw) instead of maximum-likelihood training fit.",
            "why_it_helps": "Because every model's predictive probability over all possible datasets must sum to 1, an overly flexible model spreads its prior probability thinly across many datasets and automatically pays an Occam factor penalty on simple data.",
            "why_that_matters": "Resolves the sample_support overfitting trap quantitatively without hand-tuned ad-hoc complexity penalties.",
            "fundamental_limit": "sample_support",
            "simple_picture": "A fortune-teller who predicts 'something will happen somewhere this year' gets far less credit when it rains on Tuesday than a forecaster who specifically predicted Tuesday rain.",
            "disproof_test": "If a flexible model with a wide prior assigned higher total probability mass than 1 across all datasets, the automatic Occam penalty would disappear."
        },
        "mml": {
            "question_and_purpose": "Why does probability automatically punish an overly complicated theory even when it fits the data slightly better?",
            "everyday_words": ["spread", "budget", "simple", "credit", "fit"],
            "layer_1_plain_answer": "Every model has the same fixed probability budget of one to spread across all possible datasets it could explain. A complex model can explain almost anything, so it spreads its budget very thinly. A simple model puts big bets on a narrow range of outcomes. When real data lands inside that narrow range, the simple model earns more credit than a complex model with a slightly tighter fit.",
            "answer_changing_condition": "Once enough data accumulates that the simple model's fit is genuinely wrong, the complex model's much stronger data match overcomes its complexity penalty.",
            "familiar_situation": "Betting $100 on one specific horse pays far more when it wins than splitting $1 across a hundred different horses.",
            "what_analogy_does_not_preserve": "Racetrack odds are set by a bookmaker, whereas Bayesian evidence integrates continuously over parameter volume (the Occam factor).",
            "transfer": {
                "unfamiliar_puzzle": "A physicist compares a 2-parameter linear law against a 15-parameter polynomial on 12 noisy measurements. The polynomial achieves zero training error. Why does Bayesian evidence still favor the 2-parameter line?",
                "same_mechanism_note": "The 15-parameter polynomial spreads its fixed probability budget over a vast space of wiggly curves, incurring a huge Occam factor penalty that outweighs its tiny training-error gain on 12 noisy points."
            },
            "rubric": {
                "strong": "Explains probability conservation (fixed budget of 1) and the Occam factor: the 15-parameter model spreads mass too thinly across possible datasets.",
                "partial": "Says the 15-parameter model is overfitting, without explaining why marginal likelihood automatically penalizes parameter volume.",
                "misconception": "Assumes Bayesian model selection requires adding a manual penalty term by hand because raw probability always picks the best training fit."
            },
            "precise_terms": [
                {"term": "Marginal Likelihood / Evidence P(D|H)", "plain_meaning": "How much of a model's fixed probability budget landed on the actual observed data."},
                {"term": "Occam Factor", "plain_meaning": "The ratio of posterior to prior parameter volume measuring how tightly data constrained a complex model."}
            ],
            "evidence": {
                "source_spans": ["raw-material/ch28-occams-razor.txt (MacKay Ch 28: Model Comparison and Occam's Razor, boxes-behind-tree example, Occam factor)"],
                "evidence_boundaries": "MacKay Chapter 28 shows evidence depends on prior width and requires tractable approximations (Laplace/variational/MCMC) in high dimensions.",
                "verification_script": "none"
            }
        }
    },
    {
        "slug": "variational-free-energy-kl-divergence",
        "title": "Variational Methods, Free Energy & Forward vs. Reverse KL",
        "source": "raw-material/ch33-variational-methods.txt",
        "why_ladder": {
            "what_changed": "Approximate intractable posteriors P(x) by minimizing variational free energy F(Q) = D_KL(Q || P) - log Z over a tractable distribution family Q(x).",
            "why_it_helps": "Since KL divergence is strictly nonnegative, minimizing F(Q) simultaneously pushes Q closer to P and supplies a guaranteed lower bound on log Z (evidence), converting impossible high-dimensional sums into deterministic optimization.",
            "why_that_matters": "Bypasses the boundary_constraint of exponentially large partition-function sums while exposing the mode-seeking bias of reverse KL.",
            "fundamental_limit": "boundary_constraint",
            "simple_picture": "Wrapping a simple smooth oval around the tallest peak of a jagged mountain range lets you compute its volume easily, even if you miss smaller side peaks.",
            "disproof_test": "If minimizing D_KL(Q || P) over a unimodal Gaussian Q ever spread mass evenly across two widely separated modes of P instead of locking onto one mode, reverse-KL mode-seeking would be disproved."
        },
        "mml": {
            "question_and_purpose": "When exact probability sums have too many terms to compute, how does fitting a simpler shape give both an answer and a guaranteed bound?",
            "everyday_words": ["sum", "simple", "shape", "gap", "peak"],
            "layer_1_plain_answer": "Exact inference often requires adding billions of terms, which no computer can finish. Instead, you pick a simple tractable shape and adjust it to minimize the free-energy gap to the true distribution. Because that gap can never drop below zero, every step tightens a guaranteed bound on the true answer. However, fitting a single simple shape tends to hug one main peak and ignore smaller peaks.",
            "answer_changing_condition": "If the true distribution has one smooth peak that matches your chosen simple family, the approximation becomes nearly exact with almost zero gap.",
            "familiar_situation": "Estimating the area of an irregular lake by fitting the largest rectangle inside it gives a fast guaranteed floor, though it misses narrow coves.",
            "what_analogy_does_not_preserve": "A rectangle inside a lake has hard geometric edges, whereas variational probability distributions overlap smoothly and penalize placing mass where true density is zero.",
            "transfer": {
                "unfamiliar_puzzle": "An engineer fits a single factorized Gaussian via reverse-KL variational inference to a two-humped posterior and reports tight confidence intervals around only one hump. Why did uncertainty look artificially small?",
                "same_mechanism_note": "Minimizing D_KL(Q || P) heavily penalizes placing Q mass in the low-density valley between humps, forcing Q to lock onto one peak and systematically underestimate global variance."
            },
            "rubric": {
                "strong": "Identifies reverse-KL mode-seeking behavior (avoiding the zero-density valley between modes) as the cause of underestimating spread.",
                "partial": "Notes that a single Gaussian cannot fit two humps, without explaining why reverse KL locks onto one hump instead of covering both.",
                "misconception": "Assumes variational inference always averages across all modes symmetrically like forward KL."
            },
            "precise_terms": [
                {"term": "Variational Free Energy F(Q) / ELBO", "plain_meaning": "The optimization score whose gap above the true answer equals the nonnegative KL mismatch."},
                {"term": "Reverse KL Mode-Seeking", "plain_meaning": "The tendency of D_KL(Q || P) to lock onto one peak rather than straddling empty valleys."}
            ],
            "evidence": {
                "source_spans": ["raw-material/ch33-variational-methods.txt (MacKay Ch 33: Variational free energy, Gibbs inequality, mean-field Ising approximation)"],
                "evidence_boundaries": "MacKay Chapter 33 proves F(Q) >= -log Z for any Q; variational bounds can be loose if the chosen family Q lacks correlation structure.",
                "verification_script": "none"
            }
        }
    },
    {
        "slug": "ldpc-sparse-graph-message-passing",
        "title": "Low-Density Parity-Check (LDPC) Codes & Sparse Message Passing",
        "source": "raw-material/ch47-ldpc-codes.txt",
        "why_ladder": {
            "what_changed": "Construct error-correcting codes from sparse bipartite parity-check graphs (few 1s per row/column) decoded iteratively by local belief-propagation (sum-product) message passing.",
            "why_it_helps": "Sparsity keeps per-iteration decoding cost linear in block length O(N) while long random-like sparse graphs behave locally like trees, approaching Shannon's capacity limit within fractions of a decibel.",
            "why_that_matters": "Solves both the information capacity limit and the waiting_or_movement decoding-complexity wall that made dense random block codes unusable.",
            "fundamental_limit": "waiting_or_movement",
            "simple_picture": "Solving a giant Sudoku puzzle where each clue only links a few squares lets neighbors pass quick local hints until every corrupted digit snaps back into place.",
            "disproof_test": "If dense random parity-check matrices could be decoded at the same linear O(N) time and near-capacity error rate as sparse LDPC graphs, sparsity would not be driving decoding tractability."
        },
        "mml": {
            "question_and_purpose": "How can a receiver decode giant capacity-approaching error codes in real time without checking exponentially many possible messages?",
            "everyday_words": ["sparse", "check", "hint", "pass", "fast"],
            "layer_1_plain_answer": "Dense random codes reach top speed limits, but finding the original message requires an impossibly slow global search. Making each parity check touch only a tiny sparse handful of bits turns the code into a loose network of local clues. Neighbors pass quick probability hints back and forth until errors clear out fast.",
            "answer_changing_condition": "If the sparse network has many tiny short loops, hints echo back to themselves and iterative decoding can stall.",
            "familiar_situation": "Solving a crossword puzzle by passing clues between intersecting horizontal and vertical words fixes typos far faster than testing every possible combination of letters on the grid.",
            "what_analogy_does_not_preserve": "Crossword words are discrete dictionary lookups, whereas LDPC decoding passes continuous log-likelihood ratio beliefs over noisy real-valued signals.",
            "transfer": {
                "unfamiliar_puzzle": "A 5G modem team needs near-Shannon-capacity decoding on 10,000-bit frames within microseconds. Why does a sparse parity-check graph with belief propagation beat a dense maximum-likelihood lookup?",
                "same_mechanism_note": "Dense maximum-likelihood decoding scales exponentially in block length, whereas sparse LDPC message passing runs in O(N) parallel local updates per round while approaching channel capacity."
            },
            "rubric": {
                "strong": "Contrasts exponential dense decoding against linear O(N) sparse message passing and notes the short-cycle/girth condition for reliable convergence.",
                "partial": "Says LDPC is faster and near capacity, without explaining how sparsity enables local message passing.",
                "misconception": "Assumes sparser codes automatically have weaker error correction than dense codes of the same length."
            },
            "precise_terms": [
                {"term": "Low-Density Parity-Check (LDPC) Code", "plain_meaning": "A block error code whose check matrix is almost all zeros so each check links only a few bits."},
                {"term": "Sum-Product / Belief Propagation Decoding", "plain_meaning": "Passing local probability hints back and forth across a sparse check graph until noise clears."}
            ],
            "evidence": {
                "source_spans": ["raw-material/ch47-ldpc-codes.txt (MacKay Ch 47: Gallager/MacKay LDPC codes, sparse factor graph, sum-product decoding, Shannon-limit performance)"],
                "evidence_boundaries": "MacKay Chapter 47 notes loopy belief propagation is approximate on graphs with cycles and can exhibit error floors on poorly constructed short-cycle graphs.",
                "verification_script": "none"
            }
        }
    },
]


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for spec in PACKETS:
        slug = spec["slug"]
        pkt = {
            "id": f"course_concept:{slug}",
            "title": spec["title"],
            "kind": "course_concept",
            "provenance": {
                "source": spec["source"],
                "sha256": sha256_file(spec["source"]),
                "inspection_scope": "selected_sections_read",
            },
            "review_status": "draft_awaiting_meaning_review",
            "claims_allowed": False,
            "why_ladder": spec["why_ladder"],
            "mml": spec["mml"],
        }
        (OUT_DIR / f"{slug}.json").write_text(json.dumps(pkt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    subprocess.run(["python3", "scripts/why_ladder.py", "validate-all", "analysis/why-ladder"], cwd=ROOT, check=True)
    for spec in PACKETS:
        slug = spec["slug"]
        subprocess.run(["python3", "scripts/why_ladder.py", "render", f"analysis/why-ladder/{slug}.json", "--out", f"analysis/why-ladder/{slug}.md"], cwd=ROOT, check=True)
    subprocess.run(["python3", "scripts/why_ladder.py", "audit", "analysis/why-ladder"], cwd=ROOT, check=True)
    subprocess.run(["python3", "scripts/why_ladder.py", "index", "analysis/why-ladder"], cwd=ROOT, check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
