# Adaptive reconstruction from exact prefix periods

## Frozen scope

At repository revision a42465b23380ff37c78b80634dc62f80ab0897be, the final section of library/constructions/period-history-observation-bases.md leaves open the worst-case adaptive number of prefix-period queries for unrestricted binary words. This investigation uses its diagonal and single-flip criteria. The length is known, words are identified up to letter exchange, and each query reveals the entire set of periods of one prefix. The aim is an exact deterministic worst-case bound.

Allow one proof attempt using simultaneous single-flip rivals, one revision if needed and a direct check of every rival of the proposed word for every length from 2 to 48. Compare all prefix-period sets using the definition, check the promised run bound and handle lengths 0 and 1 separately. A single non-singleton discrepancy rejects the proposed witness family. Only a uniform proof and matching reconstruction strategy establish the exact bound. A finite check alone supports a finite result.
