# GLOSSARY.md format

A `GLOSSARY.md` defines the canonical vocabulary for a single bounded context. Every term in it means one thing, and the team (and codebase) uses that exact term everywhere.

## Format

```md
# Glossary

**Order**:
A customer's request to buy one or more products.
_Avoid_: Purchase, cart, basket

**Invoice**:
A request for payment for an **Order**, sent to its **Customer** after delivery.
_Avoid_: Bill, payment request

**Customer**:
A person or organisation that places an **Order**.
_Avoid_: Client, buyer, account
```

## Rules

- **No implementation details.** No file paths, database columns, class names, or code snippets. Describe the domain, not the software.
- **No decisions or specs.** Decisions belong in ADRs; specs belong in design docs. `GLOSSARY.md` is definitions only.
- **Keep definitions tight.** One or two sentences max. Define what it IS, not what it does.
- **Bold other glossary terms inside a definition.** When a definition mentions another term, write it as `**Order**`, and let the sentence around it say how the two relate.
- **Only include terms specific to this project's context.** General programming concepts (timeouts, error types, utility patterns) don't belong even if the project uses them extensively. Before adding a term, ask: is this a concept unique to this context, or a general programming concept? Only the former belongs.
- **Use `_Avoid_` for near-synonyms.** If a term is commonly confused with another word, list the banned alternatives underneath so nobody reintroduces them.

## Multiple contexts

**Single context (most repos):** One `GLOSSARY.md` at the repo root.

**Multiple contexts:** A `GLOSSARY-MAP.md` at the repo root lists the contexts, where they live, and how they relate to each other:

```md
# Glossary map

## Contexts

- [Ordering](./src/ordering/GLOSSARY.md): receives and tracks customer orders
- [Billing](./src/billing/GLOSSARY.md): generates invoices and processes payments
- [Fulfilment](./src/fulfilment/GLOSSARY.md): manages warehouse picking and shipping

## Relationships

- **Ordering → Fulfilment**: Ordering emits `OrderPlaced` events; Fulfilment consumes them to start picking
- **Fulfilment → Billing**: Fulfilment emits `ShipmentDispatched` events; Billing consumes them to generate invoices
- **Ordering ↔ Billing**: Shared types for `CustomerId` and `Money`
```

## Discovery

- If `GLOSSARY-MAP.md` exists, read it to find contexts
- If only a root `GLOSSARY.md` exists, single context
- If neither exists, create a root `GLOSSARY.md` lazily when the first term is resolved
