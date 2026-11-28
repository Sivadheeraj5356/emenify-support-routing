# eMeNify support routing review

An independent, offline application work sample inspired by eMeNify's public description of reSOLAI: ticket triage and resolution assistance. This is not eMeNify code, an integration, an AI model or a production-ready system. All examples are synthetic.

## Try it

Download `index.html` and open it locally. It runs without a server, network, credentials or third-party libraries. Enter a synthetic ticket, or use a sample. The demo shows its matched routing categories, priority and human-review decision. Do not enter customer information.

## Design

The small deterministic baseline routes access, reliability and billing keywords. Multiple categories or no category send the ticket to human review. Outage/unavailable keywords raise priority and always require review. Input text is neither stored nor returned in the structured decision. The UI renders decisions as text, never as user-supplied HTML.

## Verify

Run `python triage.py` with Python 3. The 12 tests cover case normalization, exact-word matching, unknown and empty input, ambiguity, urgent review, deterministic ordering and no raw-text echo. The browser demo implements the same published rules. There is no claim of real-world accuracy or equivalence to reSOLAI.

## Limits and next step

Keyword baselines miss synonyms, spelling errors, context and negation. This demo is English-only and has no authentication, persistence, model, ticket API or automated assignment. A real pilot needs a permissioned labelled dataset, measured abstention/error rates, access controls, retention rules and operator sign-off. No ticket should be acted on automatically from this demo.

Company context: https://emenify.com/
