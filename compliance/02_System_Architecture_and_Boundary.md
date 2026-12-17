# System architecture and authorization boundary

**Status: draft / developer self-assessment; 2026-12-16; v0.1.**

```mermaid
flowchart LR
  U[Maintainer endpoint: external dependency] -->|Authenticated GitHub changes| R
  subgraph B[Proposed logical research boundary]
    R[Public repository] -->|Read-only checkout| C[Ephemeral CI runner workspace]
    C --> E[Public-safe evidence artifacts]
    C --> T[Nonclinical synthetic simulations]
  end
  P[Public dependency registry: external] --> C
  V[Public vulnerability sources: external] --> C
  O[Independent reviewer or sponsor: external] -->|Read public outputs| E
```
| Component | Information | Trust / responsibility |
|---|---|---|
| Repository | Public source, hypotheses, metadata | Project content; GitHub platform external |
| CI workspace | Public source, locked tools, synthetic output | Ephemeral hosted runner; no persistent secrets |
| Evidence artifact storage | Public-safe JSON, test summaries | Provider retention; not approved records system |
| Maintainer endpoint/account | Administrative credentials | Outside logical boundary; owner must secure and document |
| Package registry / advisories | Public packages and vulnerability metadata | External supply chain; verify hashes and versions |

No inbound service ports or live device interfaces are introduced by this repository. CI needs outbound HTTPS to provider, registry and vulnerability services; network controls and provider assurance unassessed. No federal data, clinical data or personal identifiers. No implied cloud authorization. Any sponsor deployment needs a separately documented operational boundary, interconnections, inventories and control responsibilities.
