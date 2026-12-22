# What can a second reading recover?

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Methods](../METHODS.md)**
<!-- COSMIC-NAV-TOP -->

Take the seven-bit word for the letter A. Its value is 65. Flipping all seven bits gives 62, the character >. Flipping them again recovers A. Now keep only the information that the pair sums to 127. Every one of the 64 complementary pairs gives that answer. The rule is reversible when one member is known. The sum alone cannot name either member.

On signed integers the same bitwise operation gives −1−x. At x = 65 the result is −66. Its low seven bits still give 62. Reducing modulo 128 returns the register reading, while the register alone leaves every integer of the form 62 + 128k possible. The two experiments below start from this distinction.

## Three studies in this collection

| Question | Read and run | Where the question leads |
| --- | --- | --- |
| Which part of the input survives a projection? | [Quotient, section and residual](the-cosmic-pattern/README.md) · [Verifier](the-cosmic-pattern/verify_cosmic_pattern.py) | [Relational Distinction](https://github.com/TheCosmicPattern/relational-distinction) gives the conditions for recovering an occurrence from multiple readings. |
| Can two consecutive changes recover an integer? | [Complement and carry](complement-and-carry/README.md) · [Verifier](complement-and-carry/verify_complement_and_carry.py) | [Collatz](https://github.com/TheCosmicPattern/collatz) follows the same start through successive steps. A check on a finite word leaves the universal trajectory question open. |
| When do two labels describe the same word? | [Seven-bit geometry](ascii-hamming-silicon/README.md) · [Verifier](ascii-hamming-silicon/verify_ascii_hamming_silicon.py) | [Rubicon](https://github.com/TheCosmicPattern/Rubicon) tests the change of position convention across all 128 inputs. |

All three studies live inside [Dossiers](../README.md). The [collection tour](dot-github/profile/README.md) gives further examples. The [account profile](https://github.com/TheCosmicPattern/TheCosmicPattern) connects the papers and software. The studies share the [Dossiers license](../LICENSE).

From the Dossiers root run

```sh
python3 -B org_constellation/the-cosmic-pattern/verify_cosmic_pattern.py
python3 -B org_constellation/complement-and-carry/verify_complement_and_carry.py
python3 -B org_constellation/ascii-hamming-silicon/verify_ascii_hamming_silicon.py
```

## Further reading

- **Root Encyclopedia & Complement Table**: [`../README.md`](../README.md) (hero visual diagram, zero-setup Colab/Binder badges, split-exact `(q, s, ker)` framework, 7-row Complement & Whole table, 6-identity `< 0.05s` verifier, and CLI commands).
- **Standalone Problem Demonstrators & Reference Benchmarks**: [`../demonstrators/README.md`](../demonstrators/README.md) (`21` standalone scripts · `python3 demonstrators/run_all.py`) and [`../benchmarks/README.md`](../benchmarks/README.md) (`10` head-to-head benchmarks · `python3 benchmarks/run_benchmarks.py`).
- **Bidirectional Sync & Ecosystem Outreach**: [`../ARCHITECTURE_AND_BIDIRECTIONAL_SYNC.md`](../ARCHITECTURE_AND_BIDIRECTIONAL_SYNC.md) (forward/reverse sync contract + `cleanroom_and_sync_gate.py`) and [`../ECOSYSTEM_OUTREACH_AND_PR_PLAYBOOK.md`](../ECOSYSTEM_OUTREACH_AND_PR_PLAYBOOK.md) (`Apache-2.0` + `CC0-1.0` release & upstream PR targets).
- **Worked Bit-Level Guide**: [`../BIT_BY_BIT_GUIDE.md`](../BIT_BY_BIT_GUIDE.md) (nine worked lessons across binary carry overlaps, 7-bit mirrors, Euclidean staircases, Fano syndromes, coset contractions, `1.000x` `[8,4,4]` streams, and `136 + 120` symplectic Paulis).
- **Complete 139-Role Dossier Index**: [`../ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md) (master directory of all 139 indexed mathematical roles across 8 Functionality Fields and 33 equation scenes).
- **Interactive CLI Explorer**: [`../methodologies/explore.py`](../methodologies/explore.py) (standard-library Python explorer: `--topic add-xor`, `ascii`, `division`, `fano`, `dot-product`, `three-rulers`, `all-splits`, `horizon-bit`, `epoch-stream`, `physics-quantum`, and `--all`).

## Check the surrounding collection

```bash
python3 demonstrators/run_all.py
python3 benchmarks/run_benchmarks.py
python3 methodologies/explore.py --all
python3 -W error methodologies/explore.py --topic all-splits
python3 methodologies/word_implication_scene_immune.py --self-test --audit-all
python3 methodologies/completion_of_understanding.py --self-test --audit-all
python3 methodologies/cleanroom_and_sync_gate.py --sync-check --cleanroom
```

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Continuum Pillars](../CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)**
<!-- COSMIC-NAV-BOTTOM -->
