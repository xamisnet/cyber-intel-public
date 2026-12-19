# Meeting Candidates — Re-ranked 2026-11-27

## Top 3 Briefing Recommendations This Week

### 1. Crux Labs (ACH-0493) ▲ NEW this cycle
- **Category:** AI Agent Evaluation / Observability
- **Why:** Crux Labs addresses a critical gap that every enterprise deploying agents faces: how to evaluate whether agents are behaving correctly at scale when human reviewers can only check ~1% of traces. Their approach — distilling expert judgment into automated evaluation suites that run on 100% of production traffic with auto-generated PRs for fixes — is a pragmatic bridge between manual review and fully autonomous agent ops. The founding team (CEO ex-Tractable North America GM, CTO ex-Meta brand engineering) and SOC 2/ISO/HIPAA compliance signal enterprise readiness despite early stage. For enterprises running customer-facing or regulated agents, Crux offers the only evaluation tool we've seen that operationalizes domain expert judgment directly.
- **Suggested question:** *"How do you handle calibration drift as expert judgment evolves, and can Crux detect agent behavior changes that are technically correct but violate unwritten policy?"*
- **Owning team:** AI Platform / Agent Ops
- **Priority:** High

### 2. aiQ Cognitive Technologies — QiD Agentic (ACH-0492) ▲ NEW this cycle
- **Category:** AI Agent Identity / Human Accountability
- **Why:** QiD Agentic offers a novel approach to a problem that regulators and CISOs are waking up to: who is accountable when an AI agent takes an action? Using neuromorphic facial recognition to create a persistent, non-biometric identity link between human and agent is category-defining. The technology is mature (aiQ has been researching neuromorphic identity since 2010, out of University of Johannesburg), and the NIST October 2026 agent identity guidelines align directly with QiD's approach. For enterprises in regulated industries needing audit trails for agent actions, this is a watch-and-evaluate technology.
- **Suggested question:** *"How does QiD Agentic integrate with existing agent orchestration platforms (LangChain, CrewAI, etc.) and identity providers (Okta, Azure AD)? Is there an API or SDK available?"*
- **Owning team:** IAM / Identity Security
- **Priority:** Medium

### 3. MindFort (ACH-0479) — carry-over
- **Category:** AI Pentesting / Autonomous Security Swarms
- **Why:** MindFort's MCP Server Pentesting capability remains the only dedicated testing tool we've catalogued for agent supply-chain security. For enterprises deploying agents with MCP servers, this is the most immediately actionable briefing.
- **Suggested question:** *"How does the MCP Server Pentesting handle custom/non-standard MCP server implementations?"*
- **Owning team:** AppSec / Red Team
- **Priority:** High

## Catalogued This Cycle (2026-11-27)
| ACH | Name | Category | Signal |
|-----|------|----------|--------|
| ACH-0492 | aiQ Cognitive Technologies (QiD Agentic) | AI Agent Identity / Human Accountability | T2 |
| ACH-0493 | Crux Labs | AI Agent Evaluation / Observability | T2 |

## Previous Top Candidates (carry-over)
- **MindFort** (ACH-0479) — AI Pentesting — briefing recommended (HIGH)
- **Mitiga AI Agent Security** (ACH-0481) — AI Agent Runtime Security — briefing recommended (MED)
- **Heal.dev** (ACH-0482) — AI Vulnerability Detection — briefing recommended (LOW)