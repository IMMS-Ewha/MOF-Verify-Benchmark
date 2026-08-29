# T-MOF-3 round-2 status

The round-2 expert-seed artifact is an 11-item numerical-comparison candidate set created in
August 2026. It asks for comparisons of specific values reported in cited papers and probes
method/condition comparability rather than computational harness execution.

- Items: 11
- Gold distribution: Yes 5, No 4, Uncertain 2
- Design: numerical comparisons requiring specific values from cited papers.
- Source-canonical hash: `0e744024fb4a9e3bbfbff01a68159386dd06656a73809b9600f8428c4c0f60fb`
- Anonymous candidate-record hash: `a1e41dbcf8bff3c739d6861411a2166cb18eff64715ba6739592ce46bcb34260`
The candidate file is structurally valid, but the current benchmark membership specification and
evaluation wiring both define T-MOF-3 as 117 items without these 11. Therefore rc3 includes every
round-2 record under `candidates/t-mof-3-expert-seed-round-2/`, while keeping it outside the canonical
117-item T-MOF-3 files and hashes until the meeting decides whether T-MOF-3 becomes 128 items.
