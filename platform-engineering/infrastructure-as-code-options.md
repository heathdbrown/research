---
type: note
summary: Terraform vs OpenTofu vs Pulumi vs Crossplane, and how to choose between them.
tags: [platform-engineering, iac, terraform, opentofu, pulumi, crossplane]
updated: 2026-12-12
---

# Infrastructure as Code Options

Four linked tools, three ways to get the same outcome: describe desired infrastructure, diff it against reality, then reconcile. State, drift, and review are the hard parts in all of them.

## Terraform

HashiCorp's IaC tool. You write HCL, use providers from the [Terraform Registry](https://registry.terraform.io/), and run plan/apply through the CLI. HCP Terraform adds hosted collaboration and policy; Terraform Enterprise is the self-managed tier. The docs also cover policy, a Terraform MCP Server, provider use, and certification paths.

Best fit: a large existing HCL codebase, provider breadth, and a vendor support contract.

## OpenTofu

A Terraform fork created by Gruntwork, Spacelift, Harness, env0, Scalr, and others after HashiCorp moved Terraform from an open-source license to the BUSL. The project is hosted by LF Projects under MPL-2.0, at version 1.13.x, with its own registry.

Funding is unusually transparent on the [supporters page](https://opentofu.org/supporters/): Harness, Spacelift, and env0 each cover 5 FTEs for at least five years, Scalr covers 3, Gruntwork covers 1, while Buildkite provides package hosting and Cloudflare provides hosting and services.

Best fit: same workflow and HCL skills as Terraform, but a hard requirement to stay on an open-source license. Before migrating, work through the fork's own FAQ on state compatibility, provider coverage, module sources, and future Terraform compatibility; do not assume parity.

## Pulumi

IaC in general-purpose languages: TypeScript, Python, Go, .NET, plus YAML and HCL. The CLI and SDKs are open source; Pulumi Cloud is the commercial control surface. Around the core it sells ESC for centralized config and secrets (Vault, AWS Secrets Manager, Azure Key Vault, OIDC short-lived credentials), discovery and governance (policy as code, drift, audit), agents, delivery, and an IDP for golden-path self-service. The company states SOC 2 Type II certification.

Best fit: teams that want type checking, unit tests, and shared libraries for infrastructure, or that want code agents working in the same language as the application.

## Crossplane

A CNCF, Apache-2.0 framework, created by Upbound, that turns Kubernetes into a control plane for anything. Providers extend it to cloud APIs; compositions assemble resources; custom APIs expose a self-service surface with RBAC and policy behind it. Crossplane v2 extends the model to application control planes, not just infrastructure.

Best fit: a Kubernetes-native organization that wants to publish its own declarative API and have it reconciled continuously. The trade-off is operating a control plane and designing compositions, which is more platform engineering than Terraform's per-change apply.

## Choosing

| Situation | Pick |
|---|---|
| Existing HCL, broad provider coverage, vendor support wanted | Terraform |
| Same workflow, must remain fully open source | OpenTofu (verify state, providers, modules first) |
| Want typed languages, tests, and application-language reuse | Pulumi |
| Want a self-service Kubernetes API that reconciles continuously | Crossplane |

These are layers, not always alternatives. Terraform, OpenTofu, or Pulumi can provision the cluster and the Crossplane control plane; Crossplane then operates resources behind your API; Backstage or Port presents that API to developers. Choose the IaC engine for how changes are authored, and a control plane only if you need a standing API for self-service.

## References

- [Terraform documentation](https://developer.hashicorp.com/terraform)
- [OpenTofu FAQ](https://opentofu.org/faq/)
- [OpenTofu supporters](https://opentofu.org/supporters/)
- [Pulumi](https://www.pulumi.com)
- [Crossplane](https://www.crossplane.io)
