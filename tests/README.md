# Standard-Library Unit Test Suite (`tests/`)

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Methods](../METHODS.md)**
<!-- COSMIC-NAV-TOP -->

Run discovery and the deliberate failures with the standard library.

```bash
python3 -B -W error methodologies/cleanroom_and_sync_gate.py --unit
```

Keep Python assertions enabled. The release, benchmark, figure and folded-position commands each have to refuse both `-O` and `PYTHONOPTIMIZE=1` with their own diagnostic. A program can otherwise print a successful result after Python has removed the comparisons that support it.

### What remains certain when the source is ambiguous?

In the [diamond](../shipping_pack/E3_SLAM_HOLONOMY_BRIEF.md#what-remains-certain-when-both-heights-change) the rise from 1 to 2 survives a single faulty measurement. The test solves for the transport on each of three symbols directly. All 5,616 cases, with at most one replacement, occupy 3,456 distinct reports. Every other vertex combination has at least one ambiguous report. The gate substitutes the faulty route through zero for the recovered rise.

The [figure test](test_suite.py) covers each reported line in turn and propagates the other rises from site 0. Each remaining graph is connected. This recovers every possible [repair](../assets/README.md#which-line-would-you-remeasure) independently of the cycle solver. The test reads the node heights and line endpoints, the two printed surveys and their accessible description. It tries a new measurement that leaves one repair, both or neither. [Which instruments are reused together?](../benchmarks/README.md#which-way-should-the-surveyor-go)

In each theme the release gate changes one conclusion, removes a rival, mixes heights, changes just the description and swaps a dashed line, one fault at a time. It also moves the epoch band and duplicates the peak. The first maximum stays at frame 30 even when only 58 frames remain below the cutoff. The named test must reject each change for its own reason. Deleting, skipping or emptying that test prevents release.

Changing only the text table must fail while the images still agree. Another check uses the pair 03 and 12. Replacing one shared instrument with two distinct ones preserves each line’s possible readings and breaks their joint guarantee. Emptying the measurement test would let that change pass, so the gate requires its rejection too.

For [marked erasures](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#what-can-be-certified-when-the-source-remains-unknown), all 128 erasure patterns on seven positions are checked. Each clean word and each single surviving error must have the correct parities. Join clean words when the same report can fit both. The test checks that the recovered parities distinguish exactly the connected components of this graph. The gate leaves a wrong parity in positions 4 and 5.

### Which observations have to stay together?

The [attention test](test_public_api_and_packaging.py) exercises the weighted merge used by the demonstrator. Four keys and their two midpoints both give a response of 3/5. Adding one zero-valued entry of unit weight changes those answers to 15/29 and 1/2. The test checks the exact sums and compares the running implementation with each fraction. Run it on its own from the repository root with `PYTHONPATH=.:tests python3 -B -m unittest test_public_api_and_packaging.TestPublicApiAndGitHubStandards.test_memory_response_through_a_gap`. [Weights and derivation](../benchmarks/README.md)

For the [72 addresses](../PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md#which-distinctions-persist-while-the-description-changes), the largest tie at each selection size shared by both descriptions stays the same. The test checks the actual members across all 5,120 selections. Exchanging 64 and 65 in the report for WHERE alone preserves all class sizes and the entire list of successful selections. It changes who shares the record of 13. Moving the NOT tie from 69 to 68 in the source columns changes which selections suffice. Both faults must be detected.

For [a shared unknown modulus](../PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md#what-changes-when-the-modulus-is-unnamed), the test checks all 144 labelled records against integer division. The gate exchanges 69 and 70 between the joint assignments. Every local choice survives. Both new assignments violate the common modulus and the sum of the outer entries changes. The gate requires the failure at that association.

Run `python3 -B demonstrators/presentation_deck_hamming_instrument.py` from the repository root to see the competing assignments. All eleven reports admitting either divisor can occur together. The test adds each of the 122 remaining reports individually. Each settles the shared divisor. For the [changing links](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#which-addresses-can-change-together) it compares every assignment across all 16 selections of AB, AC, BC and ABC. Dropping BC when only AB and BC hold must expose the spurious freedom at C.

The [shared record proof](../CONCEPTS/SCENE_DOSSIER.md#one-record-under-changing-conditions) concerns 1,293 records across 33 tables with 1,501 occurrences. Each label assignment must decode with either named column available. A deliberate collision preserves the minimum number of labels. The thermal test removes one indirect route at a contrast of 1/7 while retaining a closed direct contact. The release check requires each fault to fail at its own example.

Other checks cover the public API and doctests, character signs, seven-port conservation, rectangular Casorati spikes, frame displacement, prime splitting and Euler mass, Collatz Laws 9–11 and conditional cycle bounds, codeword closure (88 AND and 256 XOR results in the code), ten benchmarks and SVG synchronization.

The [release check](../methodologies/cleanroom_and_sync_gate.py) runs discovery and requires a recorded success for each named test. A skipped or missing test leaves its claim open. The [recovery tests](test_recovery.py) reconstruct the allowed observations from strict UTF-8 decoding and inspect the inverse calls made by the [demonstration](../demonstrators/unicode_math_homograph_sanitizer.py). They also attempt a false report with zero calls, a restricted alphabet, a repeated call, extra prefix bits and wrong answers at specific scalars.

At nine omitted scalar bits the prefix has 120 possible values. For each prefix all 64 low byte-XOR values occur with all eight syndromes. The seventh bit of the masked byte XOR is always one, since only the first byte contributes there. This gives 120 × 64 × 8 = 61,440 records. The remaining 16 bits achieve the least fixed binary width for this domain because 15 bits provide only 32,768 words. Erasing any one of those 16 positions creates a collision. The 16 examples in U+2060–U+206F alone would hide the need for the syndrome. See the [notation argument](../FIELDS/05_NOTATION/00_NOTATION_ATLAS.md).

**What if the required test itself stops checking?** After a clean run the release check substitutes a wrong result at U+FFFF and, independently, a one-tick error at arrival 99 in the [timing function](../demonstrators/non_von_neumann_epoch_and_untime_control.py). In each run it requires the actual call at that occurrence and the predicted failure from the named test. An empty test, skip or unrelated error fails this check. These controls cover those contacts. Other claims need their own controls.

For timing, each of the sixteen masks with even weight and zero XOR of lane indices has zero syndrome. One means all arrivals were punctual. Each other mask permits early and late arrivals at the same affected lanes. The test compares two opposite signed schedules for every mask under all sixteen choices of section, including the repeated punctual control. It checks the actual 512 calls against an independently enumerated multiset. A different section changes the decomposition of the mask while each next tick remains the measured arrival plus that lane’s period.

The [signed quotient calculation](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#which-exclusions-move-together) continues the timing check through four arrivals. The release gate also changes a later return by one entire period at a contracted clock rate. That fault preserves the phase. Acceptance requires observing its consequence on the actual schedule. Integer ticks and exact rational ticks are supported. A floating approximation requires an explicit conversion outside this calculation.

At the [simultaneous vacancies](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#which-vacancies-are-forced-together), the release check gives the correct total at every place and the correct number of decompositions. The false record contains C + C twice and omits B + D. Both sums are valid. The test must reject the missing incidence at multiplicity two. It enumerates unordered contributions directly for multiplicities one through nine, independently of the formula for the feasible region.

The [carry test](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#the-carry-already-present-in-the-contributors) adds the individual low bits at every place. The inverse receives just the final loads and the total of the resulting carries. Adding one to that total must fail on this family. At the same ten loads, replacing the answer for carry four by the valid answer for carry two must also fail. The release check injects that substitution.

The [vacancy identity](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#where-a-vacancy-and-a-carry-give-the-same-information) counts propagated carries too. The test compares each column with division of the combined low parts and checks the digit sums independently. The release gate stops the propagation of eight binary ones after the first column. It requires a failure at that exact input. The named assignment check compares every deletion of one name through six contributors and keeps the assignment counts at each deletion.

[Changing the unit](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#when-changing-the-unit-reverses-a-carry) can preserve the total across all columns while changing individual carries. At scale 53 the gate swaps the binary columns of widths 2 and 4. The sum stays zero. The named test must reject the swap by comparison with the actual additions at all ten places. It uses unequal surrounding loads and propagates the incoming carries.

For [signed occurrences](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-all-carry-measurements-recover-without-a-given-total) the inverse receives only a magnitude bound and the observed carry at each requested multiplier and width. The test forms these readings from Euclidean residues and compares the entire returned incidence with the original inputs and results. It checks every query, including the single measurement at bound one. A sign reversal preserves balance and the number of terms. The release check requires that this error be caught.

The [unordered step test](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#recovering-the-signed-starts-with-every-step-out-of-order) starts with integer occurrences. The reconstruction has only the carry measurements, a magnitude bound and crossing counts. The release check complements the recovered starts of the return to 2. Each individual transfer remains correct. The assignment fails. A different challenge uses eight locally valid transitions whose total is zero. Even their arrival transfers balance. The predicted failure must occur at the original integers.

The [string test](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#the-same-carry-in-a-held-string) compares the slope of each discrete Green function with the actual carry matrix and recovers the contact polynomial from signed modes. Replacing the signs by absolute values leaves every squared amplitude intact. The gate requires a failure for opposite equal forces at thirds. The rational tests concern the specified ideal model.

The [joint trace test](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-can-a-stationary-instrument-miss-throughout-the-motion) compares traveling waves from alternating loads on up to 48 spans. The waves are linear between successive arrivals. Equality at the marks therefore checks the intervening displacements too. The first mode missing at the midpoint is 2 and at a third it is 3. Taking the larger of those answers loses the joint condition. The release test requires rejection of that substitution at these positions.

At the [fixed support](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-is-measurable-at-the-support-that-never-moves) the test compares the actual signed loading to the reconstruction from carry levels over one transit. The release check substitutes loads on 3, 7, 11 for those on 1, 5, 9. That preserves the entire displacement traces at a half and a third. The support check must fail at the original marks. Repeated levels and a common calibration shift are included.

Levels 9 and 6 lasting 1 and 2 time units give offset 7. The gate substitutes the unweighted mean while preserving the load at one third. Subdivision and time rescaling must preserve the load and offset. With the clock varying [inside a span](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#which-rates-belong-to-the-interval), flattening its rate preserves duration but changes the mean from 7/12 to 1/2.

[Release in motion](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-if-the-string-is-already-moving) requires the recovered velocity even when the first transit is silent. For a yielding support another fault preserves the force at the ends and midpoint and preserves its integral. The polynomial between them must disagree. At a matched damper a false stationary contact preserves the zero outgoing wave. The test checks motion there and energy balance at junctions through twelve branches.

With [changing damping](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-changes-while-the-returned-power-stays-the-same) the gate reverses the signed shift while preserving all powers. It also substitutes the uncertainty of a matched interval for an isolated match. At a heating junction it exchanges impedances among the same waves. The change must appear in the integrated response inside the span. Independent decimal logarithms check the rational enclosure.

For a [moving reference](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-if-the-recording-reference-moves), the observation patterns through six branches include records with no complete branch. The gate replaces a known collective force by an unresolved one when every midpoint is missing. The test must reject that substitution even though each individual force really is unresolved.

At the [four returning waves](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#can-the-returning-waves-fix-a-moving-reference) removing the return equations preserves both local balances. The joint test must lose the unique solution. It also checks the free and inconsistent cases, an unrecorded channel, reordered contacts, the transposed carry differences and the [residual argument](../RESIDUAL/RESIDUAL_DOSSIER.md).

The [thermal match](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#which-initial-heats-permit-the-recorded-motion) test keeps the entire power history and reverses the wave after its zero. The gate must catch acceptance of the resulting velocity jump. At a quiet interval it checks the slopes where the motion enters and leaves, including changes of clock.

For a [gap in the signed record](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-can-move-inside-a-gap-in-the-signed-record), exchanging pulses keeps every duration with its amplitude, preserves the displacement and leaves the final heat unchanged. The gate requires a failure in the integrals weighted by the heat actually present during each pulse.

The [offset test](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-survives-a-change-of-rule) changes the odd rule through positive and negative offsets. At 13 the deliberate replacement has the correct transfer counts even at the arrivals. The counts at the original integers expose the error. At 1 the elimination and the direct shortcut calculation must agree.

The inventory check reverses a link at fixed counts and compares native records with the joint observations in all 33 tables. At zero current a flux reading can hide the difference between energy and coenergy. The check also uses nonzero currents and simultaneous variations of the current, material coefficient and energy reference.

The [alphabet comparison](../CONCEPTS/SCENE_DOSSIER.md#which-distinctions-depend-on-the-description) uses all 64 selections of the six native observations. It checks the exact classes of occurrences, including a repeated inscription and a change of parity assignments that preserves their counts.

Adding the three-bit syndrome of the seven-bit word leaves the full distinctions unchanged. The test checks all 128 selections of the enlarged family and every linear bit of the syndrome. In the separate oscillator calculation it verifies the signs and relative magnitudes at each energy, including all five accelerations compatible with zero instantaneous energy rate.

In the clean-room copy [`check_living_dossiers`](../methodologies/cleanroom_and_sync_gate.py) inspects every page in `LIVING_DOSSIER_CHECKS`, including the presentation atlas and the assignment and shared-contact arguments, alongside the record passages across 132 pages and the link inventory in [`character_registry.py`](../methodologies/character_registry.py). Other differences still need individual review.

To run the 21 demonstrations, check the reported counts and test the exported files in isolation, use

```bash
python3 -B -W error demonstrators/run_all.py
python3 -B -W error methodologies/cleanroom_and_sync_gate.py --sync-check --cleanroom
```

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Continuum Pillars](../CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)**
<!-- COSMIC-NAV-BOTTOM -->
