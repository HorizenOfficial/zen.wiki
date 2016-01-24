# Devops

We need to integrate homu (#304) and set up a dockerized building environment (#376). This will help us accept outside contributions easier. This should probably be a priority for us in the short term.

# Required circuit changes / libzerocash improvements

## Security issues in the circuit which need to be addressed

* The faerie gold vulnerability needs to be fixed. (#98)
* h<sub>i</sub> uniqueness should be guaranteed by the circuit. (#663)
* hash-for-data substitution should be assessed to determine if we're actually vulnerable to this. (#404)

## Performance-critical circuit changes

* Consider adopting single-input pours and a special value commitment scheme to roughly halve the circuit cost and transaction size (#647)
* Integrate a subset-sum hash function into the accumulator and circuit to decrease the circuit cost by nearly 80% (#40)
* Decide how many outputs a pour should have (#237)
* Decide on an optimal merkle tree depth (#16)

## Misc. issues

* The serialization of our public parameters is not optimal. The proving key includes a serialized r1cs instance, which we could (and do) generate at runtime. We may also be able to compress the keys further.
* The serialization of proofs is also suboptimal in the same respects.
* The incremental merkle tree is broken in many ways. Copy constructors on it don't behave properly (#591), it is not variable-depth so it is not (trivially) forwards compatible with depth-changes in the circuit (#649), the witnesses it produces are not optimal or ergonomic (#20), and the list goes on. It really needs to be refactored.
* libzerocash requires dependencies it does not actually need
* We need to switch from ECIES to crypto_box[_seal] so that addresses aren't so huge (#558)
* We need to be in control of libsnark's PRNG