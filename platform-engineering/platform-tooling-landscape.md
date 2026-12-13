---
type: note
summary: How the Platform Engineering tooling landscape is organized, and where portals, IaC, and control planes fit.
tags: [platform-engineering, idp, developer-portal, iac]
updated: 2026-12-12
---

# Platform Tooling Landscape

The Platform Engineering community's [tooling landscape](https://platformengineering.org/platform-tooling) sorts platform tools into layers ("planes") and categories, based on hundreds of real internal developer platform (IDP) setups. It is a map of the market, not a ranking: descriptions are vendor-supplied and inclusion is not an endorsement.

## The planes

| Plane | Covers | Linked examples |
|---|---|---|
| Developer Control Plane | Developer portal, software catalog, self-service actions, scaffolding | Backstage, Port |
| Integration & Delivery Plane | CI, CD, GitOps, environment promotion | none in this issue |
| Resource Plane | Compute, data, networking, registries, infrastructure as code | Terraform, OpenTofu, Pulumi |
| Observability Plane | Monitoring, logging, APM, FinOps, incident response | none in this issue |
| Security Plane | Identity, secrets, policy, scanning, supply chain | none in this issue |
| Other Tools | DevOps platforms and tools that span or fall outside the planes | none in this issue |

Within each plane the landscape filters by category: IaC, developer portal/service catalog, platform orchestrator, infrastructure control planes, CI/CD pipeline, cluster management, secrets, policy control, and roughly 30 more.

## Where the linked tools sit

| Tool | Plane | Category | Openness |
|---|---|---|---|
| [Backstage](https://backstage.io/demos) | Developer Control | Developer portal/service catalog | Open source framework, CNCF project |
| [Port](https://platformengineering.org/tools/port) | Developer Control | Developer portal/service catalog | Closed-source commercial product |
| [Terraform](https://developer.hashicorp.com/terraform) | Resource | IaC | HashiCorp product; paid HCP Terraform and Enterprise tiers |
| [OpenTofu](https://opentofu.org/supporters/) | Resource | IaC | Open source, MPL-2.0, hosted by LF Projects |
| [Pulumi](https://www.pulumi.com) | Resource | IaC, plus an IDP product | Open-source CLI and SDKs; commercial Pulumi Cloud |
| [Crossplane](https://www.crossplane.io) | Resource and orchestrator | Infrastructure control plane | Open source, Apache 2.0, CNCF project |

Two tools deliberately blur the layers. Pulumi sells an IDP that sits in the Developer Control Plane, and Crossplane exposes a self-service API rather than only provisioning resources. Treat the plane assignment as where the tool starts, not where it stops.

## Developer portals: Backstage vs Port

| | Backstage | Port |
|---|---|---|
| Model | Framework and plugin ecosystem you assemble and host | No-code product you configure |
| Catalog | Software catalog with entity model and TechDocs | General-purpose catalog of blueprints, entities, and relations |
| Self-service | Build with plugins and your own automation | Forms and workflows loosely coupled to GitHub, Azure Pipelines, Terraform, or any automation |
| Extra surfaces | TechDocs, Tech Insights, Cost Insights, 120+ plugins at Spotify | Scorecards for DORA and readiness metrics, TTL-based environment cleanup |
| Cost shape | Engineering time to build and maintain | License plus configuration time |
| Source | Open source | Closed source |

Pick Backstage when you want to own the portal and already have engineers to build plugins; pick Port when time-to-value matters more than customization. Both are frontends: provisioning still happens in IaC, CI/CD, or a control plane.

## Selection heuristics

- Map the developer journey (scaffold, build, deploy, observe, pay) to planes. Empty cells are the platform backlog, not a shopping list.
- Fill one plane at a time, and one tool per plane until scale forces a second.
- A portal does not provision anything by itself; it calls the delivery pipeline, IaC, or control plane underneath.
- IaC is the long-lived decision. See [infrastructure-as-code-options.md](infrastructure-as-code-options.md).

## References

- [Platform Tooling Landscape](https://platformengineering.org/platform-tooling)
- [Backstage demos](https://backstage.io/demos)
- [Port profile](https://platformengineering.org/tools/port)
- [Crossplane](https://www.crossplane.io)
- [Pulumi](https://www.pulumi.com)
